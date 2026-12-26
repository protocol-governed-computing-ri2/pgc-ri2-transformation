----------------------------- MODULE TwoChanges -----------------------------
(* One request makes two outside changes, A then B. Commits may be refused, answers may get lost, the
   platform may stop at any moment, and the outside system may say no. *)
EXTENDS Naturals
CONSTANTS Tries,          \* how many attempts the request gets
          KeyOfRequest,   \* the key comes from the request and the step, not from the attempt
          NoteFirst,      \* the effect note is durable before the platform acts
          Misfit,         \* the workflow declares an outcome for a change that no longer fits
          NamesEach,      \* the outcome names each change that stands
          Two,            \* the run makes a second change after the first
          Facts           \* the values the decision can take: 0 means "do not act"
Steps == IF Two THEN {"A", "B"} ELSE {"A"}
VARIABLES fact, seen, pc, try, note, world, keys, end, says
vars == <<fact, seen, pc, try, note, world, keys, end, says>>
(* note[s]: "none", or the content noted and whether a receipt came. world[s]: how many times the outside
   system made the change. keys: the keys that system has seen. end: the committed outcome. *)
NoNote == [has |-> FALSE, of |-> 0, receipt |-> "none"]
Init == /\ fact \in Facts /\ seen = 0 /\ pc = "read" /\ try = 1 /\ note = [s \in Steps |-> NoNote]
        /\ world = [s \in Steps |-> 0] /\ keys = {} /\ end = "open" /\ says = {}
Other == /\ fact' \in Facts /\ fact' # fact /\ end = "open" /\ UNCHANGED <<seen, pc, try, note, world, keys, end, says>>
Read  == /\ pc = "read" /\ end = "open" /\ seen' = fact /\ pc' = (IF fact = 0 THEN "commit_no" ELSE "A_note")
         /\ UNCHANGED <<fact, try, note, world, keys, end, says>>
Key(s) == IF KeyOfRequest THEN <<s, 0>> ELSE <<s, try>>
Stands == {s \in Steps : note[s].has /\ note[s].receipt # "refused"}
After(s) == IF s = "A" /\ Two THEN "B_note" ELSE "commit_yes"
WriteNote(s) ==
  /\ pc = (IF s = "A" THEN "A_note" ELSE "B_note")
  /\ IF KeyOfRequest /\ note[s].has
     THEN /\ UNCHANGED note
          /\ pc' = IF note[s].of # seen THEN "commit_misfit"
                   ELSE IF note[s].receipt = "done" THEN After(s)
                   ELSE IF note[s].receipt = "refused" THEN "commit_failed" ELSE (IF s = "A" THEN "A_act" ELSE "B_act")
     ELSE /\ note' = IF NoteFirst THEN [note EXCEPT ![s] = [has |-> TRUE, of |-> seen, receipt |-> "none"]] ELSE note
          /\ pc' = IF s = "A" THEN "A_act" ELSE "B_act"
  /\ UNCHANGED <<fact, seen, try, world, keys, end, says>>
Act(s) ==
  /\ pc = (IF s = "A" THEN "A_act" ELSE "B_act")
  /\ \/ /\ world' = IF Key(s) \in keys THEN world ELSE [world EXCEPT ![s] = @ + 1]
        /\ keys' = keys \cup {Key(s)}
        /\ \/ note' = [note EXCEPT ![s] = [has |-> TRUE, of |-> seen, receipt |-> "done"]] /\ pc' = After(s) /\ UNCHANGED try
           \/ UNCHANGED note /\ pc' = (IF try < Tries THEN "read" ELSE "spent") /\ try' = (IF try < Tries THEN try + 1 ELSE try)
     \/ /\ Key(s) \notin keys /\ UNCHANGED <<world, keys, try>>
        /\ note' = [note EXCEPT ![s] = [has |-> TRUE, of |-> seen, receipt |-> "refused"]] /\ pc' = "commit_failed"
  /\ UNCHANGED <<fact, seen, end, says>>
Name(e) == IF NamesEach THEN Stands ELSE IF e = "yes" THEN Steps ELSE IF e = "misfit" THEN {"A"} ELSE {}
Settle(e) == end' = e /\ says' = Name(e) /\ pc' = "ended" /\ UNCHANGED <<fact, seen, try, note, world, keys>>
Again == IF try < Tries THEN pc' = "read" /\ try' = try + 1 /\ UNCHANGED <<fact, seen, note, world, keys, end, says>>
         ELSE pc' = "spent" /\ UNCHANGED <<fact, seen, try, note, world, keys, end, says>>
CommitYes == pc = "commit_yes" /\ IF seen = fact THEN Settle("yes") ELSE Again
CommitNo  == pc = "commit_no"  /\ IF seen # fact THEN Again ELSE IF Stands # {} /\ Misfit THEN Settle("misfit") ELSE Settle("no")
CommitBad == pc = "commit_failed" /\ IF seen = fact THEN Settle("failed") ELSE Again
CommitMis == pc = "commit_misfit" /\ IF Misfit THEN (IF seen = fact THEN Settle("misfit") ELSE Again) ELSE Settle("no")
Stop == /\ pc \notin {"read", "ended", "spent"} /\ Again
Next == Other \/ Read \/ (\E s \in Steps : WriteNote(s) \/ Act(s)) \/ CommitYes \/ CommitNo \/ CommitBad \/ CommitMis \/ Stop
Spec == Init /\ [][Next]_vars

Happened == {s \in Steps : world[s] > 0}
NeverTwice  == \A s \in Steps : world[s] <= 1
NothingHidden == \A s \in Happened : note[s].has
Accounted   == end # "open" => Happened \subseteq says
=============================================================================
