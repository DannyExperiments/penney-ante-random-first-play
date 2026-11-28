import Std
namespace FairWord
variable {A : Type}

def Period {n : Nat} (p : Nat) (w : Fin n → A) :=
  ∀ (i : Nat) (h : i+p<n), w ⟨i,by omega⟩ = w ⟨i+p,h⟩

def extend {n p : Nat} (pos : 0 < p) (s : Fin p → A) (i : Fin n) : A :=
  s ⟨i.val%p,Nat.mod_lt _ pos⟩

theorem is_period {n p : Nat} (pos : 0<p) (s : Fin p → A) :
    Period (n:=n) p (extend pos s) := by
  intro i hi
  simp [extend]

def initial {n p : Nat} (cut : p ≤ n) (w : Fin n → A) (i : Fin p) : A :=
  w ⟨i.val, by omega⟩

theorem recover_prefix {n p : Nat} (pos : 0<p) (cut : p≤n) (s : Fin p → A) :
    initial cut (extend pos s) = s := by
  funext i
  simp [initial,extend,Nat.mod_eq_of_lt i.isLt]

theorem recover_word {n p : Nat} (pos : 0<p) (cut : p≤n) (w : Fin n → A)
    (h : Period p w) : extend pos (initial cut w) = w := by
  have all (j : Nat) : ∀ hj : j<n, w ⟨j%p,by have := Nat.mod_lt j pos;omega⟩ = w ⟨j,hj⟩ := by
    induction j using Nat.strongRecOn with
    | ind j ih =>
      intro hj
      by_cases small : j < p
      · congr 1; exact Fin.ext (Nat.mod_eq_of_lt small)
      · have back : j-p<j := by omega
        have step := h (j-p) (by omega)
        have prev := ih (j-p) back (by omega)
        have plus : (j-p)+p=j := by omega
        have res : (j-p)%p=j%p := by
          conv => rhs; rw [←plus]
          simp
        calc
          w ⟨j%p,_⟩ = w ⟨(j-p)%p,_⟩ := by congr 1;exact Fin.ext res.symm
          _ = w ⟨j-p,_⟩ := prev
          _ = w ⟨_,_⟩ := step
          _ = w ⟨j,_⟩ := by congr 1;exact Fin.ext plus
  funext i
  exact all i.val i.isLt
end FairWord
#print axioms FairWord.is_period
#print axioms FairWord.recover_prefix
#print axioms FairWord.recover_word
