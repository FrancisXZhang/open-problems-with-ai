(set-logic QF_NRA)
; Local checks only. Gaussian integration and limiting steps are not encoded.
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

; 467: remaining conditional variances and covariance
(push 1)
(assert (and (>= b (/ 1 2)) (< b 1) (= t (- 1 b))))
(assert (not (and (= (+ (* b t) t) (- 1 (* b b))) (= (+ (* b b) (* b t)) b))))
(check-sat)
(pop 1)

; 467: second moment of a scaled nonnegative sum, p = 2
(push 1)
(assert true)
(assert (not (<= (* (+ (* x u) (* y v)) (+ (* x u) (* y v))) (* (+ (* x x) (* y y)) (+ (* u u) (* v v))))))
(check-sat)
(pop 1)

; 468: orthogonal double projection, second coordinate
(push 1)
(assert (and (= y (+ (* r x) (* q u))) (= (+ (* q q) (* r r)) 1) (> q 0) (= (* v q q) (- x (* r y)))))
(assert (not (= (- u (* y q)) (- (* v r q)))))
(check-sat)
(pop 1)

; 468: direction parameter bound
(push 1)
(assert (and (>= x 0) (<= y (* 2 x)) (>= r 0) (< r (/ 1 2)) (= (* v (- 1 (* r r))) (- x (* r y)))))
(assert (not (>= v (* (- 1 (* 2 r)) x))))
(check-sat)
(pop 1)

; 468: reversed sign forces larger residual
(push 1)
(assert (and (>= r 0) (>= x 0) (> q 0) (<= q 1) (= y (+ (* r x) (* q u))) (< y 0)))
(assert (not (>= (- u) (+ (- y) (* r x)))))
(check-sat)
(pop 1)

; 468: losing the mark can be paid by a rising term, first case
(push 1)
(assert (and (>= a 0) (>= b 0) (<= a b) (>= q 0) (>= v 0) (>= d 0) (>= c 0) (<= v (* d q))))
(assert (not (<= (- (* c a (+ 1 v)) (* c d q b)) (* c b))))
(check-sat)
(pop 1)

; 468: second case with excess logarithm
(push 1)
(assert (and (>= a 0) (>= b 0) (<= a b) (>= q 0) (>= d 0) (>= c 0) (>= v (* d q))))
(assert (not (<= (- (* c a (+ 1 v)) (* c d q b)) (+ (* c b) (* c a (- v (* d q)))))))
(check-sat)
(pop 1)

; 468: exponential cancellation, remove positive denominators
(push 1)
(assert (and (> e 0) (< r (/ 1 2)) (> l 0) (>= (* n (- 1 (* 2 r)) e e e e) l) (= (* c (- 1 (* 2 r)) e e) l) (= (* d c) e)))
(assert (not (>= (* n d e) 1)))
(check-sat)
(pop 1)

; 468: small inner product and large coordinate
(push 1)
(assert (and (> e 0) (<= e (/ 1 256)) (>= r 0) (<= (* 1000 r) e) (= y (+ (* r x) (* q u))) (>= x 0) (> y (* 2 x)) (<= q 1) (>= q (/ 3 4))))
(assert (not (and (>= u (* (- 1 (/ r 2)) y)) (<= u (* 2 y)))))
(check-sat)
(pop 1)

; 468: loss in the large-coordinate tail, common scale squared is y
(push 1)
(assert (and (>= y 0) (>= e 0) (<= b (* 8 y)) (<= (- a b) (* (/ 1 1000) e y)) (>= (- a t) (* (/ 5 18) y))))
(assert (not (<= (- a (* e (- a t))) (* (- 1 (/ e 100)) b))))
(check-sat)
(pop 1)

; 469: charge heights join through intermediate maxima
(push 1)
(assert (and (>= h 0) (>= x 0) (>= y 0) (>= z 0) (<= z h) (>= a 0) (>= b 0) (<= (- x u) a) (<= (- y v) b)))
(assert (not (<= (+ x (- y u) (- z v)) (+ h a b))))
(check-sat)
(pop 1)

; 470: exact exponent parameter inequality
(push 1)
(assert (and (>= x 0) (<= x (/ 1 256))))
(assert (not (>= (* (+ 1 (* 10 x)) (- 1 (/ x 500)) (- 1 x) (- 1 x) (- 1 x) (- 1 x)) (+ 1 x))))
(check-sat)
(pop 1)

; 470: dyadic tail weight in logarithms
(push 1)
(assert (and (>= q 1) (>= x (- q 1)) (<= x q) (>= a 0) (<= a b) (<= b 1)))
(assert (not (and (<= (* b x) q) (>= (- (* b x) (* (- b a) (- q 1))) (* a x)))))
(check-sat)
(pop 1)

; 471: one-sided derivative integral endpoint factor
(push 1)
(assert (and (>= b (/ 1 2)) (< b 1) (>= a 0) (>= x (- a)) (= (* 2 b y) x)))
(assert (not (>= y (- a))))
(check-sat)
(pop 1)

; 472: product comparison for conditional probabilities
(push 1)
(assert (and (<= 0 a) (<= a b) (<= b 1) (<= 0 x) (<= x y) (<= y 1) (<= (- b a) (* p p (/ 1 2))) (<= (- y x) (* q q (/ 1 2)))))
(assert (not (<= (- (* b y) (* a x)) (* (/ 1 2) (+ (* p p) (* q q))))))
(check-sat)
(pop 1)

; 474: covariance is preserved after softening the observation
(push 1)
(assert (and (> b 0) (= (* q q) b) (= (* a q) r)))
(assert (not (= (* a a b) (* r r))))
(check-sat)
(pop 1)

; 474: deficit survives the enlargement
(push 1)
(assert (and (>= x 0) (<= a x) (<= (* a e) (* (/ 1 4) d d (- 1 e))) (< e 1) (> e 0) (= (* y (- 1 e)) (* a e))))
(assert (not (>= (+ (- y) (* (/ 1 2) d d)) (* (/ 1 4) d d))))
(check-sat)
(pop 1)

; 475: lower bound on squared normal threshold gain
(push 1)
(assert (and (>= x 22) (> t 0) (< t 1) (= (* y (- 1 (* t t))) (+ (* (/ 1 2) x x) (- (* 4 x)) (* 8 t t)))))
(assert (not (> y 100)))
(check-sat)
(pop 1)

; 475: weighted deficit with bounded tiny tail
(push 1)
(assert (and (<= x (/ 1 1000000000)) (>= a (/ 9999 10000))))
(assert (not (< (+ (* (/ 10001 10000) (/ 99901 99998)) x) (- a (/ 1 2000)))))
(check-sat)
(pop 1)

; 475: margin at nominal level 1/20
(push 1)
(assert (and (>= x (/ 1 2)) (= d (/ 1 40000))))
(assert (not (> (* x d d (/ 1 16)) (/ 1 100000000000))))
(check-sat)
(pop 1)
