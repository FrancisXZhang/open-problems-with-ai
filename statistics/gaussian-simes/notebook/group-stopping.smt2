(set-logic QF_NRA)
; Negated scalar claims in Notes 383-389. Names are local to each implication.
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

; One update with exit
(push)
(assert (and (= u (- x y)) (>= e 0) (>= (+ y e) h)))
(assert (not (<= (+ h u) (+ x e))))
(check-sat)
(pop)

; One update while the sample stays
(push)
(assert (and (= u (- x y)) (= v (- y z))))
(assert (not (= (+ u v z) x)))
(check-sat)
(pop)

; One retained error counted only once
(push)
(assert (and (>= a 0) (>= b 0) (<= (+ a b) 1) (>= e 0)))
(assert (not (<= (+ (* a e) (* b e)) e)))
(check-sat)
(pop)

; A deleted component contributes the full remainder
(push)
(assert (and (= a (+ x y)) (= b x)))
(assert (not (= (- a b) y)))
(check-sat)
(pop)

; Correlation-density interpolation
(push)
(assert (and (<= 0 r) (<= r 1) (>= d (- (/ r 4))) (<= d (/ r 4))))
(assert (not (and (<= (* 3 (+ d (* d d))) (* r (- 1 (* d d)))) (>= (- 1 (* d d)) (/ 1 4)))))
(check-sat)
(pop)

; Opposite conditional means stay separated
(push)
(assert (and (>= x 0) (<= y (* 2 x)) (>= a (* 3 x))))
(assert (not (>= (- a y) x)))
(check-sat)
(pop)

; Small remaining integral forces many shifted rows
(push)
(assert (and (>= x 0) (<= x 1) (> a 0) (>= y (* x a (/ 1 4))) (< y (/ a 8))))
(assert (not (< x (/ 1 2))))
(check-sat)
(pop)

; Exception weights and simultaneous coverage
(push)
(assert (and (>= x (/ 1 2)) (< y (/ 1 4)) (>= z (- x y))))
(assert (not (> z (/ 1 4))))
(check-sat)
(pop)

; Shifted row exceeds the unshifted probability
(push)
(assert (and (> a 0) (>= x (- 1 (/ a 4))) (<= y (- 1 (* 2 (/ a 5))))))
(assert (not (>= (- x y) (* 3 (/ a 20)))))
(check-sat)
(pop)

; Derivative lower bound with feedback
(push)
(assert (and (>= k 0) (<= k 1) (> a 0) (>= x (* k (- (* 3 (/ a 20)) x)))))
(assert (not (>= x (* 3 (/ a 40) k))))
(check-sat)
(pop)

; Nominal level versus distance from one
(push)
(assert (and (>= h 1) (>= g 0) (<= g 1) (<= g (- h 1))))
(assert (not (>= (- h 1) (* g h (/ 1 2)))))
(check-sat)
(pop)

; Every remaining set has enough mass
(push)
(assert (and (<= 0 p) (<= p 1) (> a 0) (<= a 1) (>= d 0) (<= (* 100 d) a) (>= h 1) (>= (* p (- h 1)) (* a h (/ 1 2))) (<= (* (- p z) h (- 1 (* 4 d))) (+ p d))))
(assert (not (>= z (* 2 (/ a 5)))))
(check-sat)
(pop)

; Long schedule leaves room for rounding
(push)
(assert (and (> d 0) (<= d (/ 1 64)) (>= h 1) (<= 0 x) (<= x (/ d 4))))
(assert (not (< (+ (* (+ 1 (* 2 x)) (+ (* h (- 1 (* 4 d))) (* 2 x))) (* d h)) h)))
(check-sat)
(pop)

; Short schedule leaves room for both tails
(push)
(assert (and (> b 0) (<= b (/ 1 64)) (>= h 1) (<= 0 x) (<= x (/ b 4)) (<= 0 d) (<= d b)))
(assert (not (< (+ (* (+ 1 (* 2 x)) (+ (* h (- 1 (* 4 b))) (* 2 x))) (* d h) (* b h)) h)))
(check-sat)
(pop)

; Short schedule uses a barrier above one
(push)
(assert (and (> a 0) (<= a (/ 1 64)) (>= h (+ 1 a))))
(assert (not (> (* h (- 1 (* 4 a a a))) 1)))
(check-sat)
(pop)

; Early removal cost compared with remaining mass
(push)
(assert (and (> a 0) (<= a (/ 1 64)) (>= b a)))
(assert (not (> (- (* b a (/ 1 8)) (* 4 a a a) (* 7 a a a a a a a a a a a a a)) (/ (* a a) 32))))
(check-sat)
(pop)

; Subtracting the cost of changing the barrier
(push)
(assert (and (>= p 0) (<= p 1) (> g 0) (>= d 0) (<= (* 10 d) g) (<= g 1) (<= (* x (- 1 (* 4 d))) (+ p (- g) d))))
(assert (not (<= x (- p (/ g 2)))))
(check-sat)
(pop)

; Short rule with bounded constants
(push)
(assert (and (> a 0) (<= a (/ 1 64)) (<= 0 d) (<= d (/ (* a a) 4096))))
(assert (not (< (+ (/ (* a a) 256) d (* 4 a a a)) (/ (* a a) 8))))
(check-sat)
(pop)

; Square exponential comparison
(push)
(assert (and (> a 0) (>= x 0) (>= y 0)))
(assert (not (<= (* 4 a x y) (+ (* 4 a a y y) (* x x)))))
(check-sat)
(pop)

; Trace covariance between subspaces
(push)
(assert (and (>= t 0) (<= t x) (<= x y)))
(assert (not (<= (* t t) (* x y))))
(check-sat)
(pop)

; One squared projection controls an exceptional count
(push)
(assert (and (>= a 0) (>= b 0) (> s 0) (>= a (* s x)) (>= b (* s y)) (<= (+ a b) d)))
(assert (not (<= (* s (+ x y)) d)))
(check-sat)
(pop)

; Disjoint limiting thresholds
(push)
(assert (and (> h 1) (>= b 0) (>= w 0) (<= (+ b w) 1)))
(assert (not (> (- h w) b)))
(check-sat)
(pop)

; Two-factor cancellation in the acceptance probability
(push)
(assert (and (> h 1) (>= w 0) (> a 0) (<= (+ a w) 1) (= (* x h) (- h w)) (= (* y (- h w)) (- h w a))))
(assert (not (= (* x y h) (- h w a))))
(check-sat)
(pop)

; Maximum of an exponent on the positive ray
(push)
(assert (and (>= x 0) (>= t 0)))
(assert (not (<= (- (* 2 x t) (* t t)) (* x x))))
(check-sat)
(pop)
