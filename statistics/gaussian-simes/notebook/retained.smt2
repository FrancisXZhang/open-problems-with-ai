(set-logic QF_NRA)
; Local negated implications from the retained weight comparison.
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
(declare-const A Real)
(declare-const X Real)
(declare-const U Real)

; 398: reverse interpolation with p=1-c, difference of squared gradients
(push)
(assert (and (= p (- 1 c))))
(assert (not (= (+ (* 0.5 (- 1 p) (+ (* x x) (* y y))) (* c x y)) (* 0.5 c (+ x y) (+ x y)))))
(check-sat)
(pop)

; 398: monotone conditional transfer
(push)
(assert (and (>= p 0.5) (>= q (* 2 e)) (>= e 0)))
(assert (not (>= (* p q) e)))
(check-sat)
(pop)

; 399: positive part implies a deficit
(push)
(assert (and (>= u 0) (>= p z) (>= z 0) (<= a (+ b u)) (>= q x) (>= x (* 2 u)) (<= v (* p (- a q)))))
(assert (not (>= (- (* p b) v) (* 0.5 z x))))
(check-sat)
(pop)

; 399: the small exceptions can be dropped
(push)
(assert (and (>= x a) (>= a 0) (<= e (* 0.5 a))))
(assert (not (>= (- x e) (* 0.5 a))))
(check-sat)
(pop)

; 399: conditional derivative rearrangement
(push)
(assert (and (>= x 0) (>= c 0) (<= c 1) (>= x (* c (- u x)))))
(assert (not (>= x (* 0.5 c u))))
(check-sat)
(pop)

; 399: enough grid length
(push)
(assert (and (>= t 0) (>= t (* 4 d)) (>= x (- t (* 2 d)))))
(assert (not (>= x (* 0.5 t))))
(check-sat)
(pop)

; 400: quantile separation
(push)
(assert (and (>= v 0) (>= u v) (<= u (+ (* x x) (* 2 y))) (<= (* 4 y) v)))
(assert (not (>= (* x x) (* 0.5 v))))
(check-sat)
(pop)

; 400: a comparison of both conditional averages
(push)
(assert (and (>= y (* q (- 1 e))) (<= x (+ q e)) (<= q 1) (>= e 0)))
(assert (not (<= x (+ y (* 2 e)))))
(check-sat)
(pop)

; 401: shift for a large ray
(push)
(assert (and (>= U A) (>= X U) (>= X (* 4 b))))
(assert (not (>= (- X b (* 0.25 A)) (* 0.5 X))))
(check-sat)
(pop)

; 401: conditional second moment normalization
(push)
(assert (and (>= x 0)))
(assert (not (<= (* 4 x) (* 2 (+ 1 (* x x))))))
(check-sat)
(pop)

; 401: first moment removed by cutting the upper tail
(push)
(assert (and (> x 0) (<= (* a x x) c) (<= (* b x) c)))
(assert (not (<= (* x (+ (* a x) b)) (* 2 c))))
(check-sat)
(pop)

; 402: retained likelihood on a single atom
(push)
(assert (and (> l 0) (>= u 0) (<= f l) (>= f 0)))
(assert (not (<= (* f (ite (<= l u) l u)) (* u l))))
(check-sat)
(pop)

; 402: positive overlap
(push)
(assert (and (>= y 0) (>= w b) (> b 0) (>= q (- (* w y) e))))
(assert (not (<= (* b y) (+ q e))))
(check-sat)
(pop)

; 402: attenuated row weights
(push)
(assert (and (>= x 0) (>= a 0) (>= f 0.5) (>= (* x (+ 1 a)) (* f f))))
(assert (not (>= (* 4 x (+ 1 a)) 1)))
(check-sat)
(pop)

; 402: mass on the remaining pairs
(push)
(assert (and (>= x c) (<= y (* 0.5 c))))
(assert (not (>= (- x y) (* 0.5 c))))
(check-sat)
(pop)

; 402: cost of removing the exceptional rows
(push)
(assert (and (>= c 0) (>= q 0) (>= x 0) (>= (* j c c) (* 192 q q)) (> j 0) (<= (* j x x) (* 48 q q))))
(assert (not (<= (* 2 x) c)))
(check-sat)
(pop)

; 403: exponent for a pair of projections
(push)
(assert (and (>= b 0) (<= b 1)))
(assert (not (>= (* 4 (- 1 b)) (* (- 1 (* b b)) (+ 1 b)))))
(check-sat)
(pop)

; 403: reduction of the maximum
(push)
(assert (and (> d 0) (<= d 0.125) (<= x (+ y (* 2 d d d))) (>= x (+ h d))))
(assert (not (>= y h)))
(check-sat)
(pop)

; 403: three quantiles
(push)
(assert (and (> y x) (> x a) (>= (* (- y a) v) (+ (* (- y x) p) (* (- x a) u)))))
(assert (not (<= (* (- x a) (- u v)) (* (- y x) (- v p)))))
(check-sat)
(pop)

; 404: clipped means and the first crossing
(push)
(assert (and (> h 1) (<= b 1) (= (+ (* h q) (* b (- 1 q))) 1)))
(assert (not (= (* (- h b) q) (- 1 b))))
(check-sat)
(pop)

; 404: prefix probability increases with the loss of mass
(push)
(assert (and (> h 1) (>= u v) (<= u 1) (>= v 0)))
(assert (not (>= (* (- 1 v) (- h u)) (* (- 1 u) (- h v)))))
(check-sat)
(pop)

; 405: the lower square bound
(push)
(assert (and (> t 0) (= n (* 0.5 t)) (>= (* r t) 0.5)))
(assert (not (>= (* 16 n n r r) 1)))
(check-sat)
(pop)

; 405: count off-block pairs
(push)
(assert (and (= n (* j k))))
(assert (not (= (+ (* n (- k 1)) n (* n (- n k))) (* n n))))
(check-sat)
(pop)

; 405: the full average may include twice as many exceptional pairs as rows
(push)
(assert (and (> m 0) (>= a 0) (<= x (+ (* m m a) (* 2 m m)))))
(assert (not (<= x (* m m (+ 2 a)))))
(check-sat)
(pop)
