(set-logic QF_NRA)
; Negated scalar implications only. No simulation or verification of Gaussian integrals.
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
(declare-const e Real)
(declare-const f Real)
(declare-const g Real)
(declare-const h Real)
(declare-const i Real)
(declare-const j Real)
(declare-const k Real)
(declare-const l Real)
(declare-const m Real)
(declare-const n Real)
(declare-const o Real)
(declare-const p Real)
(declare-const q Real)
(declare-const r Real)
(declare-const s Real)
(declare-const t Real)
(declare-const u Real)
(declare-const v Real)
(declare-const w Real)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)

; Trace comparison via the residual
(push)
(assert (and (>= x 0) (>= y 0) (>= z 0) (<= x (+ y z))))
(assert (not (>= (* y y) (- (/ (* x x) 2) (* z z)))))
(check-sat)
(pop)

; Convex noise extension on the right
(push)
(assert (and (>= y 0) (>= a 0) (>= (* 2 a) b)))
(assert (not (>= (* (+ y 2) a) b)))
(check-sat)
(pop)

; First-bin variance from the deficit
(push)
(assert (and (>= c 0) (>= k 0) (>= u 0) (>= b 0) (>= e 0) (>= (* (- a x) (- v k)) (* u k c c))))
(assert (not (>= (* (- a x) v b) (+ (* (- a x) k b) (* u k c c b)))))
(check-sat)
(pop)

; One-sided deviation from an L1 bound
(push)
(assert (and (>= a 0) (>= b 0) (>= c 0) (<= a (+ (* 2 b) c))))
(assert (not (>= (* 8 b b) (- (* a a) (* 2 c c)))))
(check-sat)
(pop)

; Event mass after a perturbation
(push)
(assert (and (>= p u) (<= (- p q) (/ u 2))))
(assert (not (>= q (/ u 2))))
(check-sat)
(pop)

; Drop after moving to the next tail
(push)
(assert (and (>= p a) (>= d 0) (<= d 1) (>= (- p a) (* d (- q p)))))
(assert (not (>= (- p a) (* (/ 1 2) d (- q a)))))
(check-sat)
(pop)

; Single tail level fraction after interpolation
(push)
(assert (and (>= t 8) (> k 0) (<= k (/ 1 4)) (= (* (- 1 a) k t) 16) (>= a 0) (<= a 1)))
(assert (not (<= (+ (* a (+ 1 (/ 1 t))) (* (- 1 a) (- 1 (/ k 2)))) (- 1 (/ 7 t)))))
(check-sat)
(pop)

; Moving through a time interval of size 2/T
(push)
(assert (and (>= t 8)))
(assert (not (< (/ (- 1 (/ 7 t)) (- 1 (/ 2 t))) (- 1 (/ 1 t)))))
(check-sat)
(pop)

; Arrival concentration exponent
(push)
(assert (and (>= t 2) (>= l (* t t)) (= (* 8 t a) 1) (> a 0)))
(assert (not (<= (+ (* 2 l a a) (- (* a (/ l (* 2 t))))) (- (/ l (* 32 t t))))))
(check-sat)
(pop)

; Large rank single-step size
(push)
(assert (and (>= t 2) (>= k (* t t t t))))
(assert (not (<= (/ 1 (- k 1)) (/ 1 t))))
(check-sat)
(pop)

; Poisson jump on a bounded mean
(push)
(assert (and (<= 0 x) (<= 0 p) (>= p (/ d 3)) (<= a (/ d 6)) (>= q (* x (- p a)))))
(assert (not (>= q (* x (/ d 6)))))
(check-sat)
(pop)

; Averaging the two losses exactly once
(push)
(assert (and (> t 0) (>= c 0) (>= (+ p d) (* c x)) (<= (+ f p d) (+ 1 e))))
(assert (not (<= f (+ 1 e (- (* c x))))))
(check-sat)
(pop)

; Tail power in the tangent error
(push)
(assert (and (> g 0) (<= g (/ 1 4))))
(assert (not (> (* 2 g (- 1 (/ g 8))) g)))
(check-sat)
(pop)

; Cost of the Poisson intensity perturbation
(push)
(assert (and (> g 0) (<= g (/ 1 4))))
(assert (not (> (- g (* 2 (/ g 8))) (/ g 2))))
(check-sat)
(pop)

; Strict range after paying approximation error
(push)
(assert (and (> g 0) (<= g (/ 1 4)) (= (* 100 q) g) (= (* 300 p) g)))
(assert (not (< (+ p q) (/ g 40))))
(check-sat)
(pop)

; Negative exponent in the triple count
(push)
(assert (and (> q 0) (<= q (/ 1 400)) (>= r 0) (<= r (/ q 100)) (= (* 3 p) q)))
(assert (not (< (+ (* 6 r) p) (* q (- 1 (* 6 r))))))
(check-sat)
(pop)

; Bound in the small-average regime
(push)
(assert (and (> p 0) (>= r 0) (> c 0) (<= (* 4 c r) p)))
(assert (not (<= (- (* c r) (/ p 2)) (- (/ p 4)))))
(check-sat)
(pop)

; Three-point variance power
(push)
(assert (and (>= r 0)))
(assert (not (>= (/ 1 (+ 1 (* 2 r))) (- 1 (* 2 r)))))
(check-sat)
(pop)

; Three labels in a dyadic range
(push)
(assert (and (>= y 3)))
(assert (not (>= (* y (- y 1) (- y 2)) (* (/ 2 9) y y y))))
(check-sat)
(pop)

; Bonferroni through three successes
(push)
(assert (and (>= n 3)))
(assert (not (>= (+ n (- (/ (* n (- n 1)) 2)) (/ (* n (- n 1) (- n 2)) 6)) 1)))
(check-sat)
(pop)

; Probability in the second bin
(push)
(assert (and (= d (+ a (- (* 2 b)) c))))
(assert (not (= (+ (- c) d) (- a (* 2 b)))))
(check-sat)
(pop)

; Mixed-edge Taylor cost
(push)
(assert (and (>= r 0) (>= s (* r r))))
(assert (not (<= (* r r r) (* r s))))
(check-sat)
(pop)

; Finite-rank pair area
(push)
(assert (and (> t 0) (> w 0) (> u 0)))
(assert (not (= (* 2 (- t (+ (* (/ t w) b) (* (/ t u) (- u a))))) (* 2 t (- (/ a u) (/ b w))))))
(check-sat)
(pop)

; Simplex block bound
(push)
(assert (and (>= n 2) (>= b 0) (<= b 1)))
(assert (not (<= (/ (- 1 b) (- n 1)) (/ 2 n))))
(check-sat)
(pop)
