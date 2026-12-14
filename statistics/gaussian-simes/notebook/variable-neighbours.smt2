(set-logic QF_NRA)
; Local real-algebra implications. No Gaussian laws or asymptotic assertions are encoded.
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
(declare-const e Real)
(declare-const g Real)
(declare-const h Real)
(declare-const k Real)
(declare-const l Real)
(declare-const m Real)
(declare-const n Real)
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

; Note 448 critical annulus, log form
(push 1)
(assert (and (> a 0) (> t 0) (> x (* a t)) (= (* (+ k 1) t) 1)))
(assert (not (> (* k x) (- a x))))
(check-sat)
(pop 1)

; Note 449 schedule and monotone gap powers
(push 1)
(assert (and (> t 0) (> g 0) (< (+ t g) (/ 1 2)) (= d (+ (/ 1 2) t (/ g 4))) (= w (+ d (/ g 4))) (= l (+ w (/ g 4))) (= r (+ l (/ g 4)))))
(assert (not (and (< d w) (< w l) (< l r) (< r 1) (> (- 1 w) (/ g 2)))))
(check-sat)
(pop 1)

; Note 449 excess projection times minimal slope
(push 1)
(assert (and (>= x (* t y)) (>= t 1) (>= (* r t) 1) (>= y 0)))
(assert (not (>= (* x r) y)))
(check-sat)
(pop 1)

; Note 449 common truncated tail mass
(push 1)
(assert (and (>= c 0) (>= b 0) (>= p 0) (>= m 0) (<= m p) (<= c p) (<= y (+ (* b c) m))))
(assert (not (<= y (* (+ b 1) p))))
(check-sat)
(pop 1)

; Note 450 exponent savings
(push 1)
(assert (and (> a 0) (> r d) (> d 0) (>= u a) (>= v (* a r)) (= m (ite (<= (* u r) v) (* u r) v))))
(assert (not (> (- (* 3 m) (* (/ 5 2) a r)) (/ (* a d) 2))))
(check-sat)
(pop 1)

; Note 450 strong weighted mass bound
(push 1)
(assert (and (>= h 0) (>= b 0) (>= d 0) (>= y 0) (<= x (* h d)) (<= e b) (<= y (* e h))))
(assert (not (<= (+ x y) (* h (+ d b)))))
(check-sat)
(pop 1)

; Note 450 decomposition of soft product
(push 1)
(assert (and (>= a 0) (>= b 0) (>= c 0) (>= d 0) (<= (+ a b) m) (<= (+ c d) m) (<= b s) (<= d s)))
(assert (not (<= (* (+ a b) (+ c d)) (+ (* a c) (* 2 m s)))))
(check-sat)
(pop 1)

; Note 451 variance change
(push 1)
(assert (and (> x 0) (>= y x) (> v 0) (<= v 1) (= (* u y) (- y (* (- 1 v) x)))))
(assert (not (and (>= u v) (<= (* (- u v) x) (- y x)))))
(check-sat)
(pop 1)

; Note 451 numerator of the log density difference
(push 1)
(assert (not (= (- (* c c y y) (* (- y d) (- y d))) (+ (* (- (* c c) 1) y y) (* 2 d y) (- (* d d))))))
(check-sat)
(pop 1)

; Note 452 moment margin
(push 1)
(assert (and (> g 0) (>= (* p g) 30) (>= r (* g (/ 24 100)))))
(assert (not (>= (* r p) 7)))
(check-sat)
(pop 1)

; Note 452 expectation in the moved measure
(push 1)
(assert (and (>= b 0) (<= b k) (>= m 0) (<= m e)))
(assert (not (<= (* b m) (* k e))))
(check-sat)
(pop 1)

; Note 453 deleted shares
(push 1)
(assert (and (> a 0) (>= c (* x a)) (<= c (* d a))))
(assert (not (<= x d)))
(check-sat)
(pop 1)

; Note 453 denominator at actual location
(push 1)
(assert (and (> e 0) (> h 0) (>= m 0) (<= (* 4 m) (* e h)) (<= x (+ (* (- 1 (* 5 e)) h) (* 2 m))) (= l (- (* (- 1 (* 3 e)) h) (* 2 m)))))
(assert (not (>= (- l x) (* e h))))
(check-sat)
(pop 1)

; Note 453 remaining score after deleting labels
(push 1)
(assert (and (>= (+ b c) (- t m)) (<= a m) (= l (- t (* 2 m)))))
(assert (not (>= (- b a) (- l c))))
(check-sat)
(pop 1)

; Note 453 move retained denominator
(push 1)
(assert (and (>= h 0) (>= e 0) (>= m 0) (<= x (+ y c)) (<= (+ c (* 2 m)) (* e h)) (<= y (* (- 1 (* 5 e)) h)) (= l (* (- 1 (* 4 e)) h)) (= k (- (* (- 1 (* 3 e)) h) (* 2 m)))))
(assert (not (and (>= (- k x) (- l y)) (>= (- l y) (* e h)))))
(check-sat)
(pop 1)

; Note 454 record and error weighting
(push 1)
(assert (and (>= a 0) (>= b 0) (>= p 0) (>= q 0) (<= a (+ 1 p)) (<= b q)))
(assert (not (<= (* a b) (+ b (* p q)))))
(check-sat)
(pop 1)

; Note 454 fractional replacement
(push 1)
(assert (and (>= a 0) (>= b 0) (< (+ a b) k) (< k l) (= (* p (- l b)) a)))
(assert (not (and (>= p 0) (< p 1))))
(check-sat)
(pop 1)

; Note 454 convex forward accounting
(push 1)
(assert (and (>= p 0) (<= k l) (= (* p (- l b)) a)))
(assert (not (<= (+ (* p k) (* (- 1 p) y)) (+ x y (- a x) (* p (- b y))))))
(check-sat)
(pop 1)

; Note 455 finite union budget
(push 1)
(assert (and (>= a 0) (>= b 0) (<= (+ a b) 1)))
(assert (not (<= (+ (* a a) (* b b)) (+ a b))))
(check-sat)
(pop 1)

; Note 456 intermediate correlation
(push 1)
(assert (and (>= n 3) (= (* q n n n n) 1) (= (* x n) 1) (>= y (- x q)) (<= y (+ x q))))
(assert (not (and (>= (* 2 n y) 1) (<= (* n y) 2))))
(check-sat)
(pop 1)

; Note 456 inverse square bound
(push 1)
(assert (and (>= n 3) (> r 0) (>= (* 2 n r) 1)))
(assert (not (>= (* 12 n n r r) 3)))
(check-sat)
(pop 1)

; Note 456 exponent for the noise and group size
(push 1)
(assert (and (>= n 3) (= (* q n n n n) 1) (= (* x n) 1)))
(assert (not (> (- (/ 1 2) x q) 0)))
(check-sat)
(pop 1)
(exit)
