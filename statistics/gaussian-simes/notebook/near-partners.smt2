(set-logic QF_NRA)
; Selected local algebra only. An unsatisfiable negation proves just that implication.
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

; 418. Gain from shortening the band of correlations
(push)
(assert (and (>= s 0) (<= s r) (<= r 1)))
(assert (not (>= (* 4 (- r s)) (* (- r s) (+ 1 r) (+ 1 s)))))
(check-sat)
(pop)

; 418. Quadratic upper bound on the log density ratio
(push)
(assert (and (>= r 0) (<= r 1)))
(assert (not (<= (- (* 2 r x y) (* r r (+ (* x x) (* y y)))) (* r (- 1 r) (+ (* x x) (* y y))))))
(check-sat)
(pop)

; 418. High correlation exponent
(push)
(assert (and (>= r (/ 1 2)) (<= r 1)))
(assert (not (<= (* 3 (- 1 r)) (+ 1 r))))
(check-sat)
(pop)

; 419. Soft score moment branch
(push)
(assert (and (>= x 0) (<= x 1) (>= y 0) (>= r 0) (<= x (+ r y)) (> x (* 2 r))))
(assert (not (<= (* x x) (* 2 y))))
(check-sat)
(pop)

; 420. Completing the square under tilt
(push)
(assert (and (= (+ (* b b) (* s s)) 1)))
(assert (not (= (- (* s s z z) (* (- z (* b y)) (- z (* b y))) (* s s y y)) (- (* (- y (* b z)) (- y (* b z)))))))
(check-sat)
(pop)

; 420. Conditional density at a tilted residual
(push)
(assert (and (= (+ (* b b) (* s s)) 1) (= y (+ (* b z) (* s x)))))
(assert (not (= (- z (* b y)) (* s (- (* s z) (* b x))))))
(check-sat)
(pop)

; 420. Two-density correlation attenuation
(push)
(assert (and (>= r (/ 1 2)) (>= b 0) (<= b 1)))
(assert (not (>= (* 2 r (- 1 (* b b))) (- 1 (* b b)))))
(check-sat)
(pop)

; 420. One-density correlation attenuation
(push)
(assert (and (>= r (/ 1 2)) (>= b 0) (<= b 1)))
(assert (not (>= (* 4 r (- 1 b)) (- 1 (* b b)))))
(check-sat)
(pop)

; 420. Concave quantile extrapolation
(push)
(assert (and (>= x (/ 3 4)) (<= x 1)))
(assert (not (<= (- 2 x) (* 5 (- x (/ 1 2))))))
(check-sat)
(pop)

; 421. Projection metric triangle
(push)
(assert (and (>= x 0) (>= y 0) (<= x k) (<= y k)))
(assert (not (<= (* (+ x y) (+ x y)) (* 4 k k))))
(check-sat)
(pop)

; 421. Separation of a near coordinate from a far one
(push)
(assert (and (>= a 0) (>= x 0) (<= (* 2 x) a) (> (+ y x) a)))
(assert (not (> (* 4 y y) (* a a))))
(check-sat)
(pop)

; 422. Variance of a signed residual
(push)
(assert (and (>= r 0) (<= r 1) (>= t 0) (= l (* t (- 1 r)))))
(assert (not (<= (* 2 t (- 1 (* r r))) (* 4 l))))
(check-sat)
(pop)

; 422. Normalisation preserves a weighted point location
(push)
(assert (and (> q 0) (>= a q) (= x (* u a)) (= q (* a y)) (= u (* z y))))
(assert (not (= x (* q z))))
(check-sat)
(pop)

; 423. Mesh margin
(push)
(assert (and (>= g 0) (<= (* 8 g) 1)))
(assert (not (>= (- (- 1 g) (* (+ 1 g) (- 1 (* 4 g)))) (* 2 g))))
(check-sat)
(pop)

; 423. Last contributing interval
(push)
(assert (and (>= w 0) (>= x 0) (>= z 0) (>= y 0) (>= k 1) (>= j k) (<= (+ x y) (* w k))))
(assert (not (<= (+ (* j x) (* k y)) (* j k w))))
(check-sat)
(pop)

; 423. Partial sum of odd weights
(push)
(assert (and (>= n 1)))
(assert (not (= (+ (* (- n 1) (- n 1)) (- (* 2 n) 1)) (* n n))))
(check-sat)
(pop)

; 423. Too few marks for a late crossing
(push)
(assert (and (> g 0) (> k 0) (>= j (* g k)) (> x 0) (>= q 0) (<= (* q j j) l) (< l (* x g g k))))
(assert (not (< (* k q) x)))
(check-sat)
(pop)

; 423. Bound on the integral with a gap
(push)
(assert (and (>= h 1) (>= a 0) (>= (* a h) 1) (>= t 0) (<= (* 2 x h) t) (>= (- l m) t)))
(assert (not (<= (+ x (* a m)) (- (* a l) x))))
(check-sat)
(pop)

; 424. Decomposition with all terms retained
(push)
(assert (and (= f (+ p x))))
(assert (not (= (- 1 (* h f)) (+ (- 1 (* h p) u) (- u (* h x))))))
(check-sat)
(pop)

; 425. Bounded marks separate after division by the largest
(push)
(assert (and (> x 0) (<= x 1) (>= y z) (>= z 0) (>= (- y z) a) (>= a 0)))
(assert (not (>= (- y z) (* a x))))
(check-sat)
(pop)

; 426. Subtracting a smaller common mark
(push)
(assert (and (>= x y) (>= y z) (>= z 0) (<= x 1)))
(assert (not (<= (- (+ x y z) (* 3 z)) (* 3 (+ (- 1 x) (- 1 y) (- 1 z))))))
(check-sat)
(pop)

; 426. Product of adjacent cosines
(push)
(assert (and (>= x 0) (<= x 1) (>= y 0) (<= y 1) (>= (- 1 x) (* a a)) (>= (- 1 y) (* b b))))
(assert (not (>= (* 4 (- 1 (* x y))) (* (+ a b) (+ a b)))))
(check-sat)
(pop)
