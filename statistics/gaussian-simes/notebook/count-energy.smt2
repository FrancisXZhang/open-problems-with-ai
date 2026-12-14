(set-logic QF_NRA)
; Negate each local implication separately. No transcendental functions are encoded.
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

; 390: weighted derivative after multiplying by 4(h+x)
(push)
(assert (and (>= h 0) (>= x 0) (>= a 0) (>= b 0) (<= y x)))
(assert (not (>= (- (* (+ (* 4 a) (* 2 b)) (+ h x)) (* 3 a y)) (* a (+ h x)))))
(check-sat)
(pop)

; 390: exact identity with v=L and z=its derivative
(push)
(assert (and (= p (* a w (- v (* 0.5 z))))))
(assert (not (= (+ p (* 0.5 (+ (* b w v) (* a u v) (* a w z)))) (* (+ (* a w) (* 0.5 b w) (* 0.5 a u)) v))))
(check-sat)
(pop)

; 390: nonnegative potential and upper bound
(push)
(assert (and (>= s 1) (= x (* h (- (* s s) 1))) (> h 0) (= u (- (* 2 x) (* 4 h (- s 1))))))
(assert (not (and (>= u 0) (<= u (* 2 x)))))
(check-sat)
(pop)

; 390: boundary term after division by h
(push)
(assert (and (>= s 1) (= x (- (* s s) 1))))
(assert (not (<= (* x x) (* x s s s))))
(check-sat)
(pop)

; 390: potential integral
(push)
(assert (and (>= w 0) (<= y (* 2.5 w)) (>= x 0) (<= (* 0.25 a) (- y x))))
(assert (not (<= a (* 10 w))))
(check-sat)
(pop)

; 391: rate of the convolution kernel
(push)
(assert (and (> d 0) (<= d 0.125) (= (* l d) (- 1 d))))
(assert (not (and (> l 0) (>= (* 5 l d) 4))))
(check-sat)
(pop)

; 391: interpolation of the two denominator bounds
(push)
(assert (and (> h 0) (>= y h) (>= y x) (>= x 0)))
(assert (not (>= (* y y y y) (* h x x x))))
(check-sat)
(pop)

; 391: high-gradient branch
(push)
(assert (and (>= n 0) (>= r 0) (<= x (+ r n)) (> x (* 2 r))))
(assert (not (<= x (* 2 n))))
(check-sat)
(pop)

; 391: low-gradient branch, one multiplication
(push)
(assert (and (>= u 0) (>= x 0) (<= x (* 2 r))))
(assert (not (<= (* u x) (* 2 r u))))
(check-sat)
(pop)

; 391: the correlation exponent
(push)
(assert (and (>= r 0) (<= r 1) (= (* x (+ 1 r)) (* 2 r))))
(assert (not (and (>= x r) (<= x 1) (<= x (* 2 r)))))
(check-sat)
(pop)

; 391: separate the time intervals
(push)
(assert (and (>= b v) (>= v t) (>= r p) (>= p 0)))
(assert (not (<= (* t r) (- (* b r) (* (- b v) p)))))
(check-sat)
(pop)

; 392: collect powers at k=10
(push)
(assert (and (= k 10)))
(assert (not (and (= (* 5 (- k 1)) 45) (= (+ (* 4 k) 1) 41) (= (- (* 5 (- k 1)) (+ (* 4 k) 1)) 4))))
(check-sat)
(pop)

; 392: cut off the averaging kernel
(push)
(assert (and (> d 0) (<= d 0.01)))
(assert (not (>= (- 1 d) (* 90 d))))
(check-sat)
(pop)

; 392: use exp(d) <= 1/(1-d) for the additive part
(push)
(assert (and (>= h 1) (> d 0) (<= d 0.01)))
(assert (not (<= (+ (* d d) (* d h)) (* 4 d h (- 1 d) (- 1 d)))))
(check-sat)
(pop)

; 393: moving threshold speed
(push)
(assert (and (>= t s) (= x (ite (> (* 0.5 s) (- s r)) (* 0.5 s) (- s r))) (= y (ite (> (* 0.5 t) (- t r)) (* 0.5 t) (- t r)))))
(assert (not (>= (- y x) (* 0.5 (- t s)))))
(check-sat)
(pop)

; 393: variance times squared threshold
(push)
(assert (and (>= t 1) (>= z (* 0.5 t)) (> a 0) (<= a (+ 2 (* 2 t)))))
(assert (not (>= (* 8 z) a)))
(check-sat)
(pop)

; 393: comparison below the barrier with exp(4d) <= 1/(1-4d)
(push)
(assert (and (> d 0) (<= d 0.01)))
(assert (not (< (+ (- 1 (* 10 d)) (* 4 d (- 1 (* 4 d)))) (- 1 (* 4 d)))))
(check-sat)
(pop)

; 393: extension on the truncated event
(push)
(assert (and (> h 0) (> d 0) (<= d 0.01) (>= b (- (* (- 1 (* 10 d)) h) (* d d d h)))))
(assert (not (>= b (* (- 1 (* 11 d)) h))))
(check-sat)
(pop)

; 393: length of final interval
(push)
(assert (and (> b 0) (> d 0) (<= d 0.01) (= v (* b (- 1 (* d d d))))))
(assert (not (and (<= b (* 2 v)) (<= (- b v) (* 2 d d d v)))))
(check-sat)
(pop)

; 393: change of barrier
(push)
(assert (and (> d 0) (<= d 0.01) (>= x 0) (<= x 1) (>= c 0) (<= (* (- 1 (* 11 d)) y) (+ x (* c d)))))
(assert (not (<= y (+ x (* d (+ 22 (* 2 c)))))))
(check-sat)
(pop)

; 394: truncation at a single observation
(push)
(assert (and (> h 0) (> m 0) (>= (* m w) 1)))
(assert (not (>= (* m h w) h)))
(check-sat)
(pop)

; 395: integrated gain
(push)
(assert (and (> a 0) (> d 0) (<= (* 4 d) a) (>= x (- a (* 2 d))) (> c 0) (>= (* y a) (* c 0.5 x))))
(assert (not (>= (* 4 y) c)))
(check-sat)
(pop)

; 396: two bases and the diagonal
(push)
(assert (and (> k 1) (= r (* 0.5 k))))
(assert (not (= (+ k (* 2 r (- r 1)) (+ (* r r) r) (- (* r r) r)) (* k k))))
(check-sat)
(pop)

; 396: location of the power threshold
(push)
(assert (and (= (* 3 w) 2) (= t (+ (* 1.5 s) a))))
(assert (not (= (* 3 (- (* w t) s)) (* 2 a))))
(check-sat)
(pop)
