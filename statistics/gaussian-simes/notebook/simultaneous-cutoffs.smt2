(set-logic QF_NRA)
; Local polynomial checks for Notes 459-465. No limit or Gaussian theorem is encoded.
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

; 459: exponents in the normal density ratio, after multiplying by twice the variance
(push 1)
(assert (= s (- 1 (* b b))))
(assert (not (= (- (* s z z) (* (- z (* b x)) (- z (* b x)))) (- (* s (- (* 2 b z x) (* b b z z))) (* b b (- x (* b z)) (- x (* b z)))))))
(check-sat)
(pop 1)

; 459: shift on a matched half-axis
(push 1)
(assert (and (>= r 0) (>= x a) (>= a 0) (>= z c) (>= c 0) (<= u 0)))
(assert (not (>= (* r (- x u) z) (* r a c))))
(check-sat)
(pop 1)

; 459: two-term weighted Cauchy step
(push 1)
(assert (and (>= a 0) (>= b 0) (>= k (+ a b))))
(assert (not (<= (* (+ (* x a) (* y b)) (+ (* x a) (* y b))) (* k (+ (* x x a) (* y y b))))))
(check-sat)
(pop 1)

; 459: numerical coefficient raised to fourth power
(push 1)
(assert true)
(assert (not (< (* 4 4 4 4 4) (* 3 5 5 5 5))))
(check-sat)
(pop 1)

; 460: a positive capped summand exceeds the tail count
(push 1)
(assert (and (>= x s) (>= w 0) (>= a 0)))
(assert (not (>= (* w a (+ (- x s) 1)) (* w a))))
(check-sat)
(pop 1)

; 460: early mass from the centered first moment
(push 1)
(assert (and (>= v 0) (>= b 0) (>= w 0) (>= p a) (> a d) (<= (* (- p d) b) w) (<= (* w w) v)))
(assert (not (<= (* (- a d) (- a d) b b) v)))
(check-sat)
(pop 1)

; 461: mixed density derivative polynomial (positive exponential)
(push 1)
(assert true)
(assert (not (= (+ q (* (+ (- (* p x)) (* q y)) (+ (- (* p y)) (* q x)))) (+ (* (+ (* p p) (* q q)) x y) (* q (- 1 (* p (+ (* x x) (* y y)))))))))
(check-sat)
(pop 1)

; 461: bound for q and integrability margin
(push 1)
(assert (and (>= r 0) (<= (* 2 r) 1) (= (* (- 1 (* r r)) q) r)))
(assert (not (and (>= q 0) (<= (* 3 q) (* 4 r)) (<= (* 6 r) 3))))
(check-sat)
(pop 1)

; 461: exponent from the arithmetic-geometric mean
(push 1)
(assert (and (>= q 0) (<= (* x x) (* 2 t)) (<= (* y y) (* 2 u))))
(assert (not (<= (* q x y) (* q (+ t u)))))
(check-sat)
(pop 1)

; 462: square geometric sum
(push 1)
(assert (and (>= a 0) (>= b (* 2 a)) (<= s (* (/ 4 3) a a))))
(assert (not (<= (+ s (* b b)) (* (/ 4 3) b b))))
(check-sat)
(pop 1)

; 462: absorb a polynomial using exponential slack
(push 1)
(assert (and (>= d 64) (>= x 0)))
(assert (not (<= (+ (* 3 x) (* (/ 1 16) d x)) (* (/ 1 8) d x))))
(check-sat)
(pop 1)

; 462: a present group must cross
(push 1)
(assert (and (>= (+ x y z w) h) (<= y d) (<= z d) (<= w (+ b (* 4 d)))))
(assert (not (>= x (- h b (* 6 d)))))
(check-sat)
(pop 1)

; 463: telescoping the product approximation
(push 1)
(assert (and (<= 0 a) (<= a b) (<= b 1) (<= 0 x) (<= x y) (<= y 1) (<= (- b a) d) (<= (- y x) e)))
(assert (not (<= (- (* b y) (* a x)) (+ d e))))
(check-sat)
(pop 1)

; 463: exponent of the second moment
(push 1)
(assert (and (> t 0) (<= t 1) (= (* (- 2 t) a) 2)))
(assert (not (and (> a 1) (>= (- a 1) (* (/ 1 2) t)))))
(check-sat)
(pop 1)

; 464: two layers and a merged covariance
(push 1)
(assert true)
(assert (not (<= (* (+ x y) (+ x y)) (* 2 (+ (* x x) (* y y))))))
(check-sat)
(pop 1)

; 465: exponents for variance and comparison
(push 1)
(assert (and (= t (/ 17 20)) (= a (/ 12 5)) (= b (/ 9 10))))
(assert (not (and (= (- t b) (- (/ 1 20))) (= (- (* 2 t) a) (- (/ 7 10))) (= (- (* 3 t) a) (/ 3 20)))))
(check-sat)
(pop 1)

; 465: surviving medium pairs for one layer, scaled by the group count
(push 1)
(assert (and (>= x (/ 1 2)) (>= b 8) (>= (* b y) (- (* b x x) 1))))
(assert (not (>= y (/ 1 8))))
(check-sat)
(pop 1)
