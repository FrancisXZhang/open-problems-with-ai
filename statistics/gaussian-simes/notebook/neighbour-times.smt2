(set-logic QF_NRA)
; Selected real-algebra implications only. No Gaussian or limit arguments are encoded.
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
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

; Note 440.1 total mass of strong neighbours
(push 1)
(assert (and (>= q 0) (>= p 1) (>= v 0) (<= (* q q) (* v p p p p)) (>= s 0) (= (* s s) v)))
(assert (not (<= q (* p p s))))
(check-sat)
(pop 1)

; Note 440.1 lower success probability by Markov
(push 1)
(assert (and (> b 0) (>= q 0) (>= m (* q (/ b 2))) (<= (* 9 m) b)))
(assert (not (< q (/ 1 2))))
(check-sat)
(pop 1)

; Note 440.3 raising a witness
(push 1)
(assert (and (> d 0) (> p 0) (>= x (/ 1 (* 2 d))) (>= a (* 2 p d))))
(assert (not (>= (* a x) p)))
(check-sat)
(pop 1)

; Note 440.4 gain on a perturbed section
(push 1)
(assert (and (>= p 1) (>= (* p r) 1) (> x 0) (>= y 0) (< (* y p) x)))
(assert (not (> (* x r) y)))
(check-sat)
(pop 1)

; Note 441.1 decomposition of the matrix estimate
(push 1)
(assert (and (>= a 0) (>= b 0) (>= c 0) (<= (* a a) (+ (* b b) (* c c)))))
(assert (not (<= a (+ b c))))
(check-sat)
(pop 1)

; Note 441.2 saved exponent
(push 1)
(assert (and (> a 0) (>= u a) (> r d) (> d 0)))
(assert (not (> (- (* 3 u r) (* (/ 5 2) a r)) (/ (* a d) 2))))
(check-sat)
(pop 1)

; Note 441.3 pairs touching an exceptional item
(push 1)
(assert (and (>= q 0) (>= h q) (>= d 0) (>= c 0) (<= x (* d (- h q))) (<= y (* q h)) (<= q c)))
(assert (not (<= (+ x y) (* h (+ d c)))))
(check-sat)
(pop 1)

; Note 442.1 variance ratio at fixed conditional centre
(push 1)
(assert (and (> x 0) (>= y x) (> v 0) (<= v 1) (= (* u y) (- y (* (- 1 v) x)))))
(assert (not (and (>= u v) (<= (* (- u v) x) (- y x)))))
(check-sat)
(pop 1)

; Note 442.2 derivative of the centred scale kernel
(push 1)
(assert (and (> a 0) (>= b 0) (>= t 0) (= y (* (- t 1) a))))
(assert (not (and (<= y (* (+ 1 t) a)) (>= y (- (* (+ 1 t) a))))))
(check-sat)
(pop 1)

; Note 443.1 weighted Cauchy estimate
(push 1)
(assert (and (>= u q) (>= q 0) (>= d 0) (>= r 0) (<= x (* q (+ (* r u) d)))))
(assert (not (<= x (* (+ d r) (+ 1 u) (+ 1 u)))))
(check-sat)
(pop 1)

; Note 443.3 high moment saving
(push 1)
(assert (and (> g 0) (>= (* p g) 30)))
(assert (not (>= (* p (- (+ (/ 1 2) g) (+ (/ 1 2) (* (/ 3 4) g)) (/ g 25))) (/ 63 10))))
(check-sat)
(pop 1)

; Note 443.3 smoothing and window powers
(push 1)
(assert (and (> g 0) (<= g (/ 1 6)) (= w (+ (/ 1 2) (/ g 2))) (= l (+ (/ 1 2) (* (/ 3 4) g))) (= d (+ (/ 1 2) (/ g 4)))))
(assert (not (and (= (- w d) (/ g 4)) (= (- l w) (/ g 4)) (<= l (/ 5 8)))))
(check-sat)
(pop 1)

; Note 444.3 high partners via projection
(push 1)
(assert (and (>= p 1) (>= q 0) (>= (* p r) 1)))
(assert (not (<= q (* p p q r r))))
(check-sat)
(pop 1)

; Note 444.5 reciprocal denominator comparison
(push 1)
(assert (and (> d 0) (>= x d) (>= y d) (>= c 0) (<= (- y x) c)))
(assert (not (<= (* (- y x) d d) (* c x y))))
(check-sat)
(pop 1)

; Note 445.2 reserve for grid and background
(push 1)
(assert (and (> h 0) (> d 0) (< d (/ 1 10)) (>= x 0) (>= c 0) (>= (+ x c) (* (- 1 (* (/ 3 2) d)) h)) (>= y (* (- 1 (/ d 3)) x))))
(assert (not (>= (+ y c) (* (- 1 (* 2 d)) h))))
(check-sat)
(pop 1)

; Note 445.3 fractional test
(push 1)
(assert (and (>= a 0) (>= b 0) (< (+ a b) k) (< k l) (= (* p (- l b)) a)))
(assert (not (and (>= p 0) (< p 1))))
(check-sat)
(pop 1)

; Note 445.4 replacement inequality
(push 1)
(assert (and (>= p 0) (<= k l) (= (* p (- l b)) a)))
(assert (not (<= (+ (* p k) (* (- 1 p) y)) (+ x y (- a x) (* p (- b y))))))
(check-sat)
(pop 1)

; Note 446.2 amplified earlier witness
(push 1)
(assert (and (>= u h) (> s 0)))
(assert (not (>= (* s u) (* s h))))
(check-sat)
(pop 1)

; Note 447.1 shared vertex, either orientation
(push 1)
(assert (and (>= q 0) (<= q (/ 1 20)) (<= (- q) x) (<= x q) (= y (+ (/ (- 1 q) 4) x))))
(assert (not (and (> y (/ 1 8)) (<= y (/ 21 40)))))
(check-sat)
(pop 1)

; Note 447.2 number of intersecting edges
(push 1)
(assert (and (>= n 4) (= (* n (- n 1) b) (* 2 (- (* 2 n) 3)))))
(assert (not (and (< (* n b) 4) (<= b 1) (> b 0))))
(check-sat)
(pop 1)

; Note 447.2 lower bound from disjoint edges
(push 1)
(assert (and (>= n 1) (= (* n q) 1) (>= (* 2 r) q) (>= b 0) (<= b 1)))
(assert (not (>= (* n n (- 1 b) r r) (/ (- 1 b) 4))))
(check-sat)
(pop 1)
(exit)
