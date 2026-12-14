(set-logic QF_NRA)
; Local implications for Notes 377-382. Only negations of the indicated scalar steps.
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

; Amplification barrier
(push)
(assert (and (< 0 g) (<= g 1) (>= h (+ 1 g)) (>= e 0) (<= (* 4096 e) g)))
(assert (not (>= (* (- 1 (* 4 e)) h) (+ 1 (/ g 2)))))
(check-sat)
(pop)

; Maximum probability after allowing a small overshoot
(push)
(assert (and (< 0 g) (<= g 1) (>= h (+ 1 g)) (>= e 0) (<= (* 4096 e) g) (<= (* h (- 1 (* 4 e)) x) (+ 1 e))))
(assert (not (<= x (- 1 (* (/ 2 5) g)))))
(check-sat)
(pop)

; Base point of the interval for log concavity
(push)
(assert (and (< 0 g) (<= g 1) (>= h (+ 1 g)) (>= e 0) (<= (* 4096 e) g)))
(assert (not (>= (* (- 1 (* 4 e)) h (- 1 (/ g 4))) (+ 1 (/ g 3)))))
(check-sat)
(pop)

; Contribution before the first cutoff
(push)
(assert (and (< 0 g) (<= g 1) (>= e 0) (<= (* 4096 e) g) (>= x (- 1 (/ g 128) e))))
(assert (not (>= (- (* x (- 1 (* 4 e))) e) (- 1 (/ g 32)))))
(check-sat)
(pop)

; Mass of small final values
(push)
(assert (and (> g 0) (<= 0 x) (<= x 1) (>= z (- 1 (/ g 32))) (<= z (+ (* x (- 1 (/ g 8))) (- 1 x)))))
(assert (not (<= x (/ 1 4))))
(check-sat)
(pop)

; A whole block remains
(push)
(assert (and (> g 0) (<= g 1) (<= x (- 1 (/ g 4))) (<= y (+ x (/ g 32))) (<= z (+ y (/ g 32)))))
(assert (not (and (< y (- 1 (/ g 8))) (<= z (- 1 (* 3 (/ g 16)))))))
(check-sat)
(pop)

; Distance above unconditional probability
(push)
(assert (and (> g 0) (>= a (- 1 (/ g 4))) (<= m (- 1 (* 2 (/ g 5))))))
(assert (not (>= (- a m) (* 3 (/ g 20)))))
(check-sat)
(pop)

; Derivative after moving the feedback term
(push)
(assert (and (> g 0) (>= a (- 1 (/ g 4))) (<= m (- 1 (* 2 (/ g 5)))) (> k 0) (<= k 1) (>= x (* k (- a x m)))))
(assert (not (>= x (* 3 (/ g 40) k))))
(check-sat)
(pop)

; Measure of bad labels after taking fourth powers
(push)
(assert (and (> x 0) (>= y 0) (>= z 0) (<= x (+ y z))))
(assert (not (<= (* x x x x) (* 8 (+ (* y y y y) (* z z z z))))))
(check-sat)
(pop)

; Disjoint probability costs
(push)
(assert (and (>= x 0) (>= y 0) (>= w 0) (<= x z) (<= y z) (<= w z) (<= (+ x y w) 1)))
(assert (not (<= (+ (* x x) (* y y) (* w w)) z)))
(check-sat)
(pop)

; Mixed derivative prefactors
(push)
(assert (and (>= q 0) (<= q (/ 1 8)) (= (* a 2 (- 1 (* q q))) (* q q)) (= (* c (- 1 (* q q))) q)))
(assert (not (and (<= a (* q q)) (<= c (* 2 q)))))
(check-sat)
(pop)

; Two interval accumulation rates
(push)
(assert (and (>= d 0) (<= d 1) (>= p 0) (= (* p p) d)))
(assert (not (and (<= (* d d d) p) (<= d p))))
(check-sat)
(pop)

; Upper scalar log mgf derivative
(push)
(assert (and (<= 0 x) (<= x (/ 1 2))))
(assert (not (>= (* 2 x (- 1 x)) x)))
(check-sat)
(pop)

; Lower scalar log mgf derivative
(push)
(assert (>= x 0))
(assert (not (>= (* x (+ 1 x)) x)))
(check-sat)
(pop)

; Small tilt for the upper tail
(push)
(assert (and (> x 0) (= s (/ x 16))))
(assert (not (<= (+ (* 2 s s) (- (* s x (/ 1 4)))) (- (/ (* x x) 128)))))
(check-sat)
(pop)

; Large tilt for the upper tail
(push)
(assert (and (> x 0) (> n 0) (>= (* x n) 4) (= (* 4 s n) 1)))
(assert (not (<= (* n (+ (* 2 s s) (- (* s x (/ 1 4))))) (- (/ x 32)))))
(check-sat)
(pop)

; Conditional quadratic displacement
(push)
(assert (and (>= x v) (>= v 4) (>= d k) (> k 0)))
(assert (not (>= (- (* (- x 1) d) (/ (* k v) 4)) (/ (* x d) 2))))
(check-sat)
(pop)

; Lower tail of the quadratic remainder
(push)
(assert (and (> x 0) (= s (/ x 8))))
(assert (not (<= (- (* s s) (* s x (/ 1 4))) (- (/ (* x x) 64)))))
(check-sat)
(pop)

; Variance to lower tail exponent
(push)
(assert (and (> x 0) (> n 0) (> v 0) (<= v (* 4 x n))))
(assert (not (>= (* 128 n x x) (* 32 v x))))
(check-sat)
(pop)

; Combining the two comparison terms
(push)
(assert (and (> x 0) (<= x 1) (>= h 1)))
(assert (not (<= (+ (* h x) (* 6 x)) (* 8 h x))))
(check-sat)
(pop)

; Initial endpoint error
(push)
(assert (and (> g 0) (<= g 1) (>= h 1)))
(assert (not (<= (* 2048 g g g) (* 4096 4096 4096 4096 h h h))))
(check-sat)
(pop)

; Moment from a squared correlation
(push)
(assert (and (> a 0) (>= r 0) (>= x 0)))
(assert (not (<= (* 4 a x r) (+ (* 4 a a r r) (* x x)))))
(check-sat)
(pop)

; The radial maximum on the positive side
(push)
(assert (and (>= x 0) (>= u 0)))
(assert (not (<= (- (* 2 u x) (* u u)) (* x x))))
(check-sat)
(pop)

; The radial maximum on the negative side
(push)
(assert (and (<= x 0) (>= u 0)))
(assert (not (<= (- (* 2 u x) (* u u)) 0)))
(check-sat)
(pop)
