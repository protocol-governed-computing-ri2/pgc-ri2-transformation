------------------------------ MODULE OneOrder ------------------------------
(* At most one order holds a unit. Runs overlap: each reads, then commits later, in any order. *)
EXTENDS Naturals
CONSTANTS Units, Orders, Slots, None,
          Holds,          \* the states in which an order holds its unit
          CheckedAtCommit, \* the platform checks uniqueness when it commits, not only when it reads
          Rechecked,      \* the platform compares the state it read with the state at commit
          Frees,          \* the operations whose commit frees the unit
          Reopen          \* the design also lets a cancelled order come back
VARIABLES stage, unit, claim, run
vars == <<stage, unit, claim, run>>

Live  == {"ordered", "paid", "picked", "shipped"}
Final == {"shipped", "cancelled"}
Moves == [pay |-> <<"ordered", "paid">>, pick |-> <<"paid", "picked">>, ship |-> <<"picked", "shipped">>,
          cancel |-> <<"ordered", "cancelled">>, expire |-> <<"ordered", "cancelled">>,
          reopen |-> <<"cancelled", "ordered">>]
Kinds == IF Reopen THEN DOMAIN Moves ELSE DOMAIN Moves \ {"reopen"}
Idle  == [kind |-> "idle", o |-> None, u |-> None]

Init == /\ stage = [o \in Orders |-> "none"] /\ unit = [o \in Orders |-> None]
        /\ claim = [u \in Units |-> None]    /\ run = [s \in Slots |-> Idle]

ReadPlace(s, o, u) == /\ run[s] = Idle /\ stage[o] = "none" /\ claim[u] = None
                      /\ run' = [run EXCEPT ![s] = [kind |-> "place", o |-> o, u |-> u]]
                      /\ UNCHANGED <<stage, unit, claim>>
ReadMove(s, k, o)  == /\ run[s] = Idle /\ stage[o] = Moves[k][1]
                      /\ run' = [run EXCEPT ![s] = [kind |-> k, o |-> o, u |-> None]]
                      /\ UNCHANGED <<stage, unit, claim>>

CommitPlace(s) == LET r == run[s] IN
  /\ r.kind = "place" /\ run' = [run EXCEPT ![s] = Idle]
  /\ IF stage[r.o] = "none" /\ (CheckedAtCommit => claim[r.u] = None)
     THEN /\ stage' = [stage EXCEPT ![r.o] = "ordered"] /\ unit' = [unit EXCEPT ![r.o] = r.u]
          /\ claim' = [claim EXCEPT ![r.u] = r.o]
     ELSE UNCHANGED <<stage, unit, claim>>

CommitMove(s) == LET r == run[s] IN
  /\ r.kind \in Kinds /\ run' = [run EXCEPT ![s] = Idle]
  /\ IF Rechecked => stage[r.o] = Moves[r.kind][1]
     THEN /\ stage' = [stage EXCEPT ![r.o] = Moves[r.kind][2]] /\ UNCHANGED unit
          /\ claim' = IF r.kind \in Frees THEN [claim EXCEPT ![unit[r.o]] = None] ELSE claim
     ELSE UNCHANGED <<stage, unit, claim>>

Next == \E s \in Slots : \/ CommitPlace(s) \/ CommitMove(s)
                         \/ \E o \in Orders : (\E u \in Units : ReadPlace(s, o, u)) \/ (\E k \in Kinds : ReadMove(s, k, o))
Spec == Init /\ [][Next]_vars

OneOrder  == \A a, b \in Orders : a # b /\ stage[a] \in Live /\ stage[b] \in Live => unit[a] # unit[b]
UnitIsFree == \A u \in Units : claim[u] # None => \E o \in Orders : stage[o] \in Holds /\ unit[o] = u
EndsStay  == [][\A o \in Orders : stage[o] \in Final => stage'[o] = stage[o]]_vars
=============================================================================
