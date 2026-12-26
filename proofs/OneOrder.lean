/-! At most one live record holds a value, in every history of overlapping runs.

A run remembers what it read. It commits later, after any number of other commits. So a history is a
list of commits, each with whatever its run remembers, however old. The theorem covers every list.

Check it with `lean OneOrder.lean`, Lean 4.37.1. It needs no library. -/

set_option linter.unusedSectionVars false

/-- What a record type declares. -/
structure Design (Stage : Type) where
  first : Stage                    -- the state a new record starts in
  moves : List (Stage × Stage)     -- the declared transitions
  holds : Stage → Bool             -- the states in which a record holds its value
  live  : Stage → Bool             -- the states the business rule speaks about

/-- The premises that construction checks in a release. Each one is a finite test. -/
structure Checked {Stage : Type} (d : Design Stage) : Prop where
  starts_holding : d.holds d.first = true
  live_holds     : ∀ s, d.live s = true → d.holds s = true
  no_return      : ∀ m ∈ d.moves, d.holds m.2 = true → d.holds m.1 = true

variable {Stage Rec Val : Type} [DecidableEq Stage] [DecidableEq Rec] [DecidableEq Val]

/-- `at r = none` means that the record does not exist yet. `claim v` is the platform's own index. -/
structure State (Stage Rec Val : Type) where
  at_   : Rec → Option Stage
  value : Rec → Val
  claim : Val → Option Rec

/-- What a run remembers when it asks to commit. -/
inductive Commit (Stage Rec Val : Type) where
  | create (r : Rec) (v : Val)
  | move (r : Rec) (from_ to : Stage)
  | change (r : Rec) (as_ : Stage) (v : Val)   -- the record takes another value
  | delete (r : Rec) (as_ : Stage)             -- the record goes, and frees any value it held

def put {A B : Type} [DecidableEq A] (f : A → B) (a : A) (b : B) : A → B := fun x => if x = a then b else f x

/-- The platform's commit. It compares what the run remembers with the state as it is now. -/
def commit (d : Design Stage) (s : State Stage Rec Val) : Commit Stage Rec Val → State Stage Rec Val
  | .create r v =>
    if s.at_ r = none ∧ s.claim v = none then
      { at_ := put s.at_ r (some d.first), value := put s.value r v, claim := put s.claim v (some r) }
    else s
  | .move r f t =>
    if s.at_ r = some f ∧ (f, t) ∈ d.moves then
      { at_ := put s.at_ r (some t), value := s.value,
        claim := if d.holds f = true ∧ d.holds t = false then put s.claim (s.value r) none else s.claim }
    else s
  | .change r f v =>
    if s.at_ r = some f ∧ s.claim v = none then
      { at_ := s.at_, value := put s.value r v,
        claim := if d.holds f = true then put (put s.claim (s.value r) none) v (some r) else s.claim }
    else s
  | .delete r f =>
    if s.at_ r = some f then
      { at_ := put s.at_ r none, value := s.value,
        claim := if d.holds f = true then put s.claim (s.value r) none else s.claim }
    else s

/-- The index says exactly which record holds each value. -/
def Agrees (d : Design Stage) (s : State Stage Rec Val) : Prop :=
  ∀ v r, s.claim v = some r ↔ (∃ g, s.at_ r = some g ∧ d.holds g = true) ∧ s.value r = v

def OneLive (d : Design Stage) (s : State Stage Rec Val) : Prop :=
  ∀ a b ga gb, s.at_ a = some ga → s.at_ b = some gb → d.live ga = true → d.live gb = true →
    s.value a = s.value b → a = b

theorem commit_keeps_agreement (d : Design Stage) (h : Checked d) (s : State Stage Rec Val)
    (hs : Agrees d s) (c : Commit Stage Rec Val) : Agrees d (commit d s c) := by
  cases c with
  | create r v =>
    by_cases hc : s.at_ r = none ∧ s.claim v = none
    · simp only [commit, ite_eq_left hc]
      intro w x
      by_cases hx : x = r <;> by_cases hw : w = v
      · subst hx; subst hw; simp [put, h.starts_holding]
      · subst hx
        have : s.claim w ≠ some x := by
          intro e; obtain ⟨⟨g, hg, _⟩, _⟩ := (hs w x).1 e; rw [hc.1] at hg; cases hg
        simp only [put, ite_eq_right hw, ite_true]
        exact ⟨fun e => absurd e this, fun e => absurd e.2.symm hw⟩
      · subst hw
        have : ¬ ((∃ g, s.at_ x = some g ∧ d.holds g = true) ∧ s.value x = w) := by
          intro e; have := (hs w x).2 e; rw [hc.2] at this; cases this
        simp only [put, ite_true, ite_eq_right hx]
        exact ⟨fun e => absurd (Option.some.inj e).symm hx, fun e => absurd e this⟩
      · simp only [put, ite_eq_right hw, ite_eq_right hx]; exact hs w x
    · simp only [commit, ite_eq_right hc]; exact hs
  | move r f t =>
    by_cases hc : s.at_ r = some f ∧ (f, t) ∈ d.moves
    · simp only [commit, ite_eq_left hc]
      intro w x
      by_cases hl : d.holds f = true ∧ d.holds t = false
      · rw [ite_eq_left hl]
        have own : s.claim (s.value r) = some r := (hs _ r).2 ⟨⟨f, hc.1, hl.1⟩, rfl⟩
        by_cases hw : w = s.value r
        · subst hw
          simp only [put, ite_true]
          constructor
          · intro e; cases e
          · rintro ⟨⟨g, hg, hh⟩, hv⟩
            by_cases hx : x = r
            · subst hx; simp at hg; subst hg; rw [hl.2] at hh; cases hh
            · rw [ite_eq_right hx] at hg
              have := (hs _ x).2 ⟨⟨g, hg, hh⟩, hv⟩
              rw [own] at this; exact absurd (Option.some.inj this).symm hx
        · by_cases hx : x = r
          · subst hx
            simp only [put, ite_eq_right hw, ite_true]
            exact ⟨fun e => absurd ((hs w x).1 e).2.symm hw, fun e => absurd e.2.symm hw⟩
          · simp only [put, ite_eq_right hw, ite_eq_right hx]; exact hs w x
      · rw [ite_eq_right hl]
        by_cases hx : x = r
        · subst hx
          have same : d.holds t = d.holds f := by
            cases hf : d.holds f <;> cases ht : d.holds t <;> simp_all
            exact absurd (h.no_return _ hc.2 ht) (by simp [hf])
          rw [hs w x]; simp [put, hc.1, same]
        · simp only [put, ite_eq_right hx]; exact hs w x
    · simp only [commit, ite_eq_right hc]; exact hs
  | change r f v =>
    by_cases hc : s.at_ r = some f ∧ s.claim v = none
    · simp only [commit, ite_eq_left hc]
      intro w x
      by_cases hf : d.holds f = true
      · rw [ite_eq_left hf]
        have own : s.claim (s.value r) = some r := (hs _ r).2 ⟨⟨f, hc.1, hf⟩, rfl⟩
        by_cases hx : x = r
        · subst hx
          by_cases hw : w = v
          · subst hw; simp [put, hc.1, hf]
          · have no : (put (put s.claim (s.value x) none) v (some x)) w ≠ some x := by
              simp only [put, ite_eq_right hw]
              by_cases ho : w = s.value x
              · simp [ho]
              · rw [ite_eq_right ho]; intro e; exact ho ((hs w x).1 e).2.symm
            constructor
            · intro e; exact absurd e no
            · rintro ⟨_, hv⟩; simp only [put, ite_true] at hv; exact absurd hv.symm hw
        · simp only [put, ite_eq_right hx]
          by_cases hw : w = v
          · subst hw
            simp only [ite_true]
            constructor
            · intro e; exact absurd (Option.some.inj e).symm hx
            · intro e; have := (hs w x).2 e; rw [hc.2] at this; cases this
          · rw [ite_eq_right hw]
            by_cases ho : w = s.value r
            · subst ho
              simp only [ite_true]
              constructor
              · intro e; cases e
              · intro e; have := (hs _ x).2 e; rw [own] at this; exact absurd (Option.some.inj this).symm hx
            · rw [ite_eq_right ho]; exact hs w x
      · rw [ite_eq_right hf]
        by_cases hx : x = r
        · subst hx
          constructor
          · intro e; obtain ⟨⟨g, hg, hh⟩, _⟩ := (hs w x).1 e
            rw [hc.1] at hg; cases hg; exact absurd hh hf
          · rintro ⟨⟨g, hg, hh⟩, _⟩
            simp only at hg; rw [hc.1] at hg; cases hg; exact absurd hh hf
        · simp only [put, ite_eq_right hx]; exact hs w x
    · simp only [commit, ite_eq_right hc]; exact hs
  | delete r f =>
    by_cases hc : s.at_ r = some f
    · simp only [commit, ite_eq_left hc]
      intro w x
      by_cases hf : d.holds f = true
      · rw [ite_eq_left hf]
        have own : s.claim (s.value r) = some r := (hs _ r).2 ⟨⟨f, hc, hf⟩, rfl⟩
        by_cases hw : w = s.value r
        · subst hw
          simp only [put, ite_true]
          constructor
          · intro e; cases e
          · rintro ⟨⟨g, hg, hh⟩, hv⟩
            by_cases hx : x = r
            · rw [ite_eq_left hx] at hg; cases hg
            · rw [ite_eq_right hx] at hg
              have := (hs _ x).2 ⟨⟨g, hg, hh⟩, hv⟩
              rw [own] at this; exact absurd (Option.some.inj this).symm hx
        · by_cases hx : x = r
          · subst hx
            simp only [put, ite_eq_right hw, ite_true]
            constructor
            · intro e; exact absurd ((hs w x).1 e).2.symm hw
            · rintro ⟨⟨g, hg, _⟩, _⟩; cases hg
          · simp only [put, ite_eq_right hw, ite_eq_right hx]; exact hs w x
      · rw [ite_eq_right hf]
        by_cases hx : x = r
        · subst hx
          simp only [put, ite_true]
          constructor
          · intro e; obtain ⟨⟨g, hg, hh⟩, _⟩ := (hs w x).1 e
            rw [hc] at hg; cases hg; exact absurd hh hf
          · rintro ⟨⟨g, hg, _⟩, _⟩; cases hg
        · simp only [put, ite_eq_right hx]; exact hs w x
    · simp only [commit, ite_eq_right hc]; exact hs

theorem agreement_gives_the_rule (d : Design Stage) (h : Checked d) (s : State Stage Rec Val)
    (hs : Agrees d s) : OneLive d s := by
  intro a b ga gb ha hb la lb hv
  have ca := (hs (s.value a) a).2 ⟨⟨ga, ha, h.live_holds _ la⟩, rfl⟩
  have cb := (hs (s.value a) b).2 ⟨⟨gb, hb, h.live_holds _ lb⟩, hv.symm⟩
  rw [ca] at cb; exact Option.some.inj cb

def empty (v : Val) : State Stage Rec Val := { at_ := fun _ => none, value := fun _ => v, claim := fun _ => none }

/-- The rule holds after every history, for every record type that passes the checks. -/
theorem one_live_always (d : Design Stage) (h : Checked d) (v : Val) (history : List (Commit Stage Rec Val)) :
    OneLive d (history.foldl (commit d) (empty v)) := by
  apply agreement_gives_the_rule d h
  have start : Agrees d (empty v : State Stage Rec Val) := by intro w r; simp [empty]
  generalize empty v = s at start
  induction history generalizing s with
  | nil => exact start
  | cons c rest ih => exact ih _ (commit_keeps_agreement d h s start c)

/-- A value that no record holds can be taken again. -/
theorem free_again (d : Design Stage) (s : State Stage Rec Val) (hs : Agrees d s) (r : Rec) (v : Val)
    (new : s.at_ r = none) (free : ∀ x g, s.at_ x = some g → s.value x = v → d.holds g = false) :
    (commit d s (.create r v)).at_ r = some d.first := by
  have : s.claim v = none := by
    cases hc : s.claim v with
    | none => rfl
    | some x => obtain ⟨⟨g, hg, hh⟩, hv⟩ := (hs v x).1 hc; rw [free x g hg hv] at hh; cases hh
  simp [commit, new, this, put]

/-! ## The shop, and the defects that break it -/

inductive S | ordered | paid | picked | shipped | cancelled deriving DecidableEq

def shop : Design S where
  first := .ordered
  moves := [(.ordered, .paid), (.paid, .picked), (.picked, .shipped), (.ordered, .cancelled)]
  holds := fun s => s != .cancelled
  live  := fun s => s != .cancelled

instance : BEq S := ⟨fun a b => decide (a = b)⟩

theorem shop_checked : Checked shop where
  starts_holding := by decide
  live_holds := by intro s; cases s <;> decide
  no_return := by decide

theorem shop_rule (history : List (Commit S Nat Nat)) : OneLive shop (history.foldl (commit shop) (empty 0)) :=
  one_live_always shop shop_checked 0 history

abbrev After (d : Design S) (h : List (Commit S Nat Nat)) := h.foldl (commit d) (empty 0)
def both (d : Design S) (s : State S Nat Nat) : Bool :=
  (match s.at_ 1, s.at_ 2 with | some a, some b => d.live a && d.live b | _, _ => false) && s.value 1 == s.value 2

/-- Defect: shipping frees the unit. `live_holds` fails, and two orders share unit 7. -/
def ship_frees : Design S := { shop with holds := fun s => s != .cancelled && s != .shipped }
example : ¬ Checked ship_frees := fun h => absurd (h.live_holds .shipped (by decide)) (by decide)
example : both ship_frees (After ship_frees [.create 1 7, .move 1 .ordered .paid, .move 1 .paid .picked, .move 1 .picked .shipped, .create 2 7]) = true := by decide

/-- Defect: a cancelled order returns. `no_return` fails, and two orders share unit 7. -/
def returns : Design S := { shop with moves := (.cancelled, .ordered) :: shop.moves }
example : ¬ Checked returns := fun h => absurd (h.no_return (.cancelled, .ordered) (by decide) (by decide)) (by decide)
example : both returns (After returns [.create 1 7, .move 1 .ordered .cancelled, .create 2 7, .move 1 .cancelled .ordered]) = true := by decide

/-- A delete frees the unit, so another order can take it. -/
example : (After shop [.create 1 7, .delete 1 .ordered, .create 2 7]).at_ 2 = some .ordered := by decide

/-- A delete that read an older state changes nothing. -/
example : (After shop [.create 1 7, .move 1 .ordered .paid, .delete 1 .ordered]).at_ 1 = some .paid := by decide

#print axioms one_live_always
#print axioms free_again
#print axioms shop_rule
