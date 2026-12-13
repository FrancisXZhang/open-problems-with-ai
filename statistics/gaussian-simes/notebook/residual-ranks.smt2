(set-logic QF_NRA)
; Each query negates one local implication. These do not verify the analytic proof.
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

; Upper bound for squared normalized time
(push)
(assert (and (>= x 0) (<= x 2)))
(assert (not (<= (+ x (* x x)) (* 3 x))))
(check-sat)
(pop)

; Off-diagonal covariance after residual smoothing
(push)
(assert (and (>= a 0) (<= a 1)))
(assert (not (= (+ (* a a) (* 2 a (- 1 a)) (* (- 1 a) (- 1 a))) 1)))
(check-sat)
(pop)

; Absolute correlation under interpolation
(push)
(assert (and (<= 0 u) (<= u 1) (<= (- c) x) (<= x c) (<= (- c) y) (<= y c) (= z (+ (* (- 1 u) x) (* u y)))))
(assert (not (and (>= z (- c)) (<= z c))))
(check-sat)
(pop)

; Integrable gap at a singular endpoint
(push)
(assert (and (<= 0 u) (<= u 1) (<= 0 b) (<= b 1) (<= (- b) x) (<= x b) (<= (- 1) y) (<= y 1) (= z (+ (* (- 1 u) x) (* u y)))))
(assert (not (>= (- 1 (* z z)) (* (- 1 u) (- 1 b)))))
(check-sat)
(pop)

; Gaussian quadratic form at two boundaries
(push)
(assert (and (<= 0 t) (>= (* x x) (* t t)) (>= (* y y) (* t t)) (<= 0 c) (<= c 1) (<= (- c) r) (<= r c)))
(assert (not (>= (* (+ 1 c) (- (+ (* x x) (* y y)) (* 2 r x y))) (* 2 t t (- 1 (* r r))))))
(check-sat)
(pop)

; Mixed boundary jump
(push)
(assert (and (<= 0 a) (<= a 1) (<= 0 b) (<= b 1) (<= 0 c) (<= c 1) (<= 0 d) (<= d 1)))
(assert (not (and (<= (- (+ a d) (+ b c)) 2) (>= (- (+ a d) (+ b c)) (- 2)))))
(check-sat)
(pop)

; Exit-mass bootstrap
(push)
(assert (and (>= x 0) (<= (* x x) (+ 2 (* (/ 1 2) (+ 1 x))))))
(assert (not (<= x 2)))
(check-sat)
(pop)

; Endpoint comparison with equal conditional means
(push)
(assert (and (= (+ a b) (+ c d))))
(assert (not (= (- a c) (- d b))))
(check-sat)
(pop)

; Conversion back to nominal level
(push)
(assert (and (>= p 0) (> h 0) (<= 0 e) (<= e (/ 1 8)) (<= (* (- 1 (* 4 e)) h p) 1)))
(assert (not (<= (* h p) (+ 1 (* 8 e)))))
(check-sat)
(pop)

; Grid slack
(push)
(assert (and (<= 0 e) (<= e (/ 1 8))))
(assert (not (<= (* (+ 1 (* 2 e)) (- 1 (* 3 e))) (- 1 e))))
(check-sat)
(pop)

; Average energy on retained rows
(push)
(assert (and (>= v 0) (<= a (/ v 2)) (= (+ a b) v)))
(assert (not (>= b (/ v 2))))
(check-sat)
(pop)

; Enough neighbors
(push)
(assert (and (> v 0) (<= v (+ (* (- 1 x) (/ v 2)) x)) (<= 0 x)))
(assert (not (>= x (/ v 2))))
(check-sat)
(pop)

; Regression scale for a selected row
(push)
(assert (and (> r 0) (> g 0) (> s 0) (= (* 2 r r) g) (= (* s s g) (* 64 l))))
(assert (not (= (* r r s s) (* 32 l))))
(check-sat)
(pop)

; Half the neighbors suffice
(push)
(assert (and (> g 0) (> h 0) (> p 0) (<= (* 32 h p) g)))
(assert (not (>= g (* 8 p (* 4 h)))))
(check-sat)
(pop)

; Conditional residual variance
(push)
(assert (and (= (* b b) (- 1 (* s s)))))
(assert (not (= (+ (* b b (- 1 (* u u))) (* s s)) (- 1 (* b b u u)))))
(check-sat)
(pop)

; Convex survival update
(push)
(assert (and (>= g 0) (<= (+ (* h p) j) (- 1 g)) (<= (* h q) (+ j e))))
(assert (not (<= (* h (+ p q)) (+ (- 1 g) e))))
(check-sat)
(pop)

; Pair exponent identity
(push)
(assert (and (<= 0 b) (<= b 1) (= (* (+ 1 b) l) (- 1 b))))
(assert (not (= (* (+ 1 b) (+ 1 l)) 2)))
(check-sat)
(pop)

; Jensen on three label probabilities
(push)
(assert (not (>= (* 3 (+ (* a a) (* b b) (* c c))) (* (+ a b c) (+ a b c)))))
(check-sat)
(pop)

; Gain for a dense group
(push)
(assert (and (>= p 0) (>= w (/ p 4)) (>= k 0)))
(assert (not (>= (* k w) (* k (/ p 4)))))
(check-sat)
(pop)

; Mass after dropping exceptional pairs
(push)
(assert (and (>= p 0) (>= a p) (<= b (/ p 2)) (<= (- a b) (+ c (/ p 4)))))
(assert (not (>= c (/ p 4))))
(check-sat)
(pop)

; Difference of two Gram covariances
(push)
(assert (and (> r 0) (>= (* a a) (* r r)) (<= (* 4 b b) (* r r))))
(assert (not (>= (* 4 (- a b) (- a b)) (* r r))))
(check-sat)
(pop)

; Energy implies many pairs
(push)
(assert (and (> v 0) (>= x 0) (<= v (+ x (* (- 1 x) (/ v 4))))))
(assert (not (>= x (* (/ 3 4) v))))
(check-sat)
(pop)

; Average square to cubic threshold
(push)
(assert (and (> v 0) (> r 0) (= (* 4 r r) v) (>= (* v v v t t) (* 64 a a)) (>= t 0) (>= a 0)))
(assert (not (>= (* r r r t) a)))
(check-sat)
(pop)

; Sparse residual example
(push)
(assert (and (> t 0) (<= d (* (/ 1 25) t))))
(assert (not (< (+ d (* (/ 3 4) t) (- t)) (* (- (/ 1 5)) t))))
(check-sat)
(pop)
