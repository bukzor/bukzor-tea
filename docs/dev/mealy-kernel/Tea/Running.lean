import Tea.Run

/-! ## A run, as a tea machine

`python/tea/core/run.py`, `Running`: so a pump steps a run as any machine, and
a monitor records it as any machine. -/

namespace Tea

variable {M C U V E S : Type} [DecidableEq U] [DecidableEq M] [Subscription U E M S]

/-- A program's run, as a tea machine. Its messages are events. At each event
    it is given, what it causes is the output of each call the run made. It
    holds and shows what the program holds and shows at the state its run has
    reached. `python/tea/core/run.py`, `Running`. -/
def running (P : Machine M C U V) : Machine E (Output C U V) U V where
  State := (Run P : Mealy.Machine E _).State
  init := (Run P : Mealy.Machine E _).init
  update st e := (((Run P).step e st).2, ((Run P).step e st).1)
  view st := P.view st.1
  subscriptions st := P.subscriptions st.1

/-- What a running program first holds and shows is what the program first
    holds and shows. -/
theorem running_first (P : Machine M C U V) :
    ((running P : Machine E _ U V).first.subscriptions, (running P : Machine E _ U V).first.view) =
      (P.first.subscriptions, P.first.view) := rfl

end Tea
