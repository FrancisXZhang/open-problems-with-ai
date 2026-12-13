(set-logic QF_NRA)
; Z3 checks the negation of each local algebraic implication.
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

; 350. Cauchy and Holder after squaring, b=w second moment
(push)
(assert (and (> b 0) (>= v 0) (>= n 0) (>= c 0) (>= z 0) (= (* z z) b) (<= (* b b) (* v c)) (<= c (* n n v z))))
(assert (not (<= (* b b b) (* n n n n v v v v))))
(check-sat)
(pop)

; 350. Weighted triangle reduction
(push)
(assert (and (>= x 0) (>= y 0) (>= z 0)))
(assert (not (<= (* 2 x y z) (+ (* x x z) (* y y z)))))
(check-sat)
(pop)

; 350. Removing the exponential on ordinary edges
(push)
(assert (not (> (- (* 7 32) 6) (* 9 24))))
(check-sat)
(pop)

; 351. Upper bound for a capped rank from Markov
(push)
(assert (and (> j 1) (> a 0) (< a 1) (>= (* j (- 1 a)) (+ 1 a))))
(assert (not (<= (* 2 a j) (* (+ 1 a) (- j 1)))))
(check-sat)
(pop)

; 351. Length of interval times minimum derivative
(push)
(assert (and (> t 0) (> w 0) (> b 0) (>= r 0) (>= (* 3 b w x) t) (>= (* 8 y) (* r r b b b w))))
(assert (not (>= (* 24 x y) (* r r t b b))))
(check-sat)
(pop)

; 351. Share upper bound for a saturated cap
(push)
(assert (and (> j 0) (>= n j) (= (* h j) 1)))
(assert (not (>= (* n h) 1)))
(check-sat)
(pop)

; 352. Pairing two grid terms after a sign flip
(push)
(assert (and (>= p 0) (<= p c) (>= b (- a)) (<= b a) (>= (- p q) (- d)) (<= (- p q) d) (>= (- f b) (- g)) (<= (- f b) g)))
(assert (not (and (<= (- (* p f) (* q b)) (+ (* a d) (* c g))) (>= (- (* p f) (* q b)) (- (+ (* a d) (* c g)))))))
(check-sat)
(pop)

; 352. Two row coefficients and the integrated derivative
(push)
(assert (and (> z 0) (= l (* z z)) (= x (* l a)) (= y (* l b)) (= (* c z) 1)))
(assert (not (= (* l l a b z c) (* x y))))
(check-sat)
(pop)

; 352. Polynomial log decay after the grid sum
(push)
(assert (not (< (* 8 (+ 6 1)) 64)))
(check-sat)
(pop)

; 353. Row radius on 2 d positions
(push)
(assert (and (>= b 300) (> d 0) (>= r 0) (<= (* b d r) 3)))
(assert (not (<= (* 2 d r 32) 1)))
(check-sat)
(pop)

; 353. Greedy selection after prior deletion
(push)
(assert (and (>= a 0) (> y 0) (> h 0) (<= (+ h (* 2 d)) (* a y)) (<= (* h k) (* a y))))
(assert (not (>= (- y (* 2 d) (* a y) h (* h k)) (* (- 1 (* 4 a)) y))))
(check-sat)
(pop)

; 353. Bound on the reciprocal in the factorial moment
(push)
(assert (and (>= a 0) (<= (* 20 a) 1)))
(assert (not (>= (* (- 1 (* 4 a)) (+ 1 (* 5 a))) 1)))
(check-sat)
(pop)

; 353. Matching count exponent where x=log(1/v), y=log L
(push)
(assert (and (> x 0) (> y 0) (>= (* d x) (+ (* 8 x) (* 16 y)))))
(assert (not (>= (* 3 d x) (+ (* 24 x) (* 48 y)))))
(check-sat)
(pop)

; 354. Ceiling in the variable exponent with x=log(1/V), y=log T
(push)
(assert (and (> x 0) (> w 0) (>= (* 2 w) x) (> y 0) (<= z (* 2 y)) (<= (* d w) (+ (* 9 w) (* 16 z)))))
(assert (not (<= (* d x) (+ (* 9 x) (* 64 y)))))
(check-sat)
(pop)

; 354. Transfer exponential moment to L/T<=11
(push)
(assert (and (>= h 0) (<= x 11) (>= x 0) (>= d 0) (<= d (+ 9 (* 64 h)))))
(assert (not (<= (* x d) (* 11 64 (+ 1 h)))))
(check-sat)
(pop)

; 354. Fixed exponent condition
(push)
(assert (and (> q 0) (> t 0) (>= s (* q t))))
(assert (not (<= (* q (+ s t)) (* (+ q 1) s))))
(check-sat)
(pop)
