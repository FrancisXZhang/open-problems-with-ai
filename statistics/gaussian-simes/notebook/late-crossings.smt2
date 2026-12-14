(set-logic QF_NRA)
; Finite algebra only. No Gaussian probability statements or limits are encoded.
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

; 480. Absorb the quadratic inequality after division by log(a)^2.
(push 1)
(assert (and (>= a 1) (>= x 0) (<= (* x x) (* a (+ 1 x)))))
(assert (not (<= x (* 2 a))))
(check-sat)
(pop 1)

; 481. Cancellation of the log density terms for one coordinate.
(push 1)
(assert true)
(assert (not (= (+ (/ (- (* x x) (* (+ x y) (+ x y))) 2) (/ (- (* x x) (* (- x y) (- x y))) 2)) (- (* y y)))))
(check-sat)
(pop 1)

; 481. Paired determinants in two dimensions.
(push 1)
(assert true)
(assert (not (= (* (- (* (+ 1 a) (+ 1 c)) (* b b)) (- (* (- 1 a) (- 1 c)) (* b b))) (- (* (- 1 (* a a) (* b b)) (- 1 (* c c) (* b b))) (* b b (+ a c) (+ a c))))))
(check-sat)
(pop 1)

; 481. Product lower bound for three squared eigenvalues.
(push 1)
(assert (and (>= a 0) (>= b 0) (>= c 0) (<= (+ a b c) (/ 1 4))))
(assert (not (>= (* (- 1 a) (- 1 b) (- 1 c)) (/ 3 4))))
(check-sat)
(pop 1)

; 481. Powers for the gradient, the displacement and the cross threshold.
(push 1)
(assert (and (> d 0) (<= d (/ 1 8))))
(assert (not (and (< (/ d 8) (* (/ 3 16) d)) (< (* (/ 3 16) d) (/ d 4)) (= (- (/ d 2) (/ d 16) (/ d 4)) (* (/ 3 16) d)))))
(check-sat)
(pop 1)

; 482. Powers for smoothing and for the rotation moment.
(push 1)
(assert (and (> d 0) (<= d (/ 1 8)) (> (* k d) 32)))
(assert (not (and (< (- 1 d) (- 1 (* (/ 3 4) d))) (< (- 1 (* (/ 3 4) d)) 1) (< (* k (- (/ d 8) (* (/ 3 4) d))) (- 20)))))
(check-sat)
(pop 1)

; 483. Adjacent bands on the exponent scale.
(push 1)
(assert (and (> d 0) (= a (/ d 32))))
(assert (not (< (- 1 (/ d 16)) (- 1 a))))
(check-sat)
(pop 1)

; 483. Expired weight on the one-sided soft score.
(push 1)
(assert (and (> e 0) (<= e (/ 1 100)) (= n (* e e e))))
(assert (not (< (+ (/ e 10) (/ (/ e 10) (- 1 n))) (/ e 3))))
(check-sat)
(pop 1)

; 484. Room to charge the current set after the three deletions.
(push 1)
(assert (and (> e 0) (>= h 1) (>= u (* (- 1 (* 2 e)) h)) (= b (* (- 1 (* 4 e)) h))))
(assert (not (>= (- u e) b)))
(check-sat)
(pop 1)

; 484. Relative movement, using exp(C a^(-d/4)) <= 1+epsilon/4.
(push 1)
(assert (and (> e 0) (<= e (/ 1 100)) (>= h 1) (>= c 0) (<= c h) (= n (* e e e))))
(assert (not (<= (+ (/ e 3) (* (+ 1 (/ e 4)) (+ c (* 15 n h)))) (+ c (* e h)))))
(check-sat)
(pop 1)

; 485. Three contributions to the height record with nonnegative declines u,v,w.
(push 1)
(assert (and (>= u 0) (>= v 0) (>= w 0) (<= a (+ (- x k) u)) (<= b (+ (- y x) v)) (<= c (+ (- z y) w)) (<= z h)))
(assert (not (<= (+ a b c) (+ (- h k) u v w))))
(check-sat)
(pop 1)

; 485. Cost of the extra mass of the kernel.
(push 1)
(assert (and (> e 0) (<= e (/ 1 100)) (= n (* e e e))))
(assert (not (<= (- (/ 1 (- 1 n)) 1) (* 2 e e e))))
(check-sat)
(pop 1)

; 486. The randomized charge lies in the unit interval.
(push 1)
(assert (and (> l k) (>= x 0) (>= y 0) (< (+ x y) k) (= (* p (- l y)) x)))
(assert (not (and (>= p 0) (< p 1))))
(check-sat)
(pop 1)

; 486. The exact excess in the continuation inequality.
(push 1)
(assert (= x (* p (- l y))))
(assert (not (= (- (+ x r (* p (- y r))) (+ (* k p) (* (- 1 p) r))) (* p (- l k)))))
(check-sat)
(pop 1)

; 487. Move the deficit on the right side of the section bound.
(push 1)
(assert (and (>= s 1) (> c 0) (>= a b) (>= b x) (>= (* s (- b x)) (* c (- a b)))))
(assert (not (>= (* s (+ 1 c) (- b x)) (* c (- a x)))))
(check-sat)
(pop 1)

; 488. Convert a retained pair bound to the stated lower bound.
(push 1)
(assert (and (>= b 0) (> c 0) (>= (* 16 (+ 1 b) (+ 1 b) y) (/ c 2)) (= z (/ y 64))))
(assert (not (>= (* 2048 (+ 1 b) (+ 1 b) z) c)))
(check-sat)
(pop 1)
