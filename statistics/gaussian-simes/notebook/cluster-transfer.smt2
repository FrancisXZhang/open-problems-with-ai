; Real arithmetic behind Notes 498-508.
; 498. Averages with positive mass at zero.
(set-logic QF_NRA)
(declare-const h Real)
(declare-const m Real)
(declare-const f Real)
(assert (and (> h 1) (> f 0) (< f 1) (>= (+ f (* (- 1 f) m)) h)))
(assert (not (>= (* (- m h) (- 1 f)) (* (- h 1) f))))
(check-sat)

; 498. Rescaling margin, b*lambda = 1+d/a.
(reset)
(set-logic QF_NRA)
(declare-const a Real)
(declare-const z Real)
(declare-const d Real)
(declare-const r Real)
(assert (and (> a 0) (>= z a) (> d 0) (= (* a (- r 1)) d)))
(assert (not (>= (* r z) (+ z d))))
(check-sat)

; 501. Adding the remaining nonexceptional members repairs a partial set.
(reset)
(set-logic QF_LRA)
(declare-const w Real)
(declare-const l Real)
(declare-const a Real)
(declare-const t Real)
(assert (and (> w 0) (< l (/ w 10)) (>= a (- (/ w 2) l)) (<= t (/ w 10000))))
(assert (not (> a (* 3 t))))
(check-sat)

; 502. The negative-part estimate.
(reset)
(set-logic QF_LRA)
(declare-const m Real)
(declare-const d Real)
(declare-const r Real)
(assert (and (>= m 0) (>= r 0) (<= (/ m 2) (+ (ite (> d 0) d 0) r))
             (<= (* (/ 2 5) (ite (< d 0) (- d) 0)) r)))
(assert (not (>= d (- (/ m 2) (* 4 r)))))
(check-sat)

; 502. The missed weight compensates the small within-group error.
(reset)
(set-logic QF_NRA)
(declare-const s Real)
(declare-const t Real)
(declare-const m Real)
(assert (and (>= s 0) (<= t (/ s 10000)) (>= m 0)))
(assert (not (>= (* m s) (* 4 t m))))
(check-sat)

; 503. Mass lost by the greedy interval covering.
(reset)
(set-logic QF_LRA)
(declare-const w Real)
(declare-const t Real)
(declare-const r Real)
(assert (and (> w 0) (> t 0) (<= t (/ w 20000)) (<= r (/ t 100))))
(assert (not (< (* 8 (+ (* 20 r) t)) (/ w 100))))
(check-sat)

; 503. Intersecting the 85 percent core and the eligible centers.
(reset)
(set-logic QF_LRA)
(declare-const e Real)
(declare-const k Real)
(assert (and (>= k (/ 85 100)) (>= e (/ 98 100))))
(assert (not (>= (- (+ k e) 1) (/ 83 100))))
(check-sat)

; 504. At least 35 percent is available to control the representative.
(reset)
(set-logic QF_LRA)
(declare-const s Real)
(declare-const k Real)
(assert (and (>= s (/ 1 2)) (>= k (/ 85 100))))
(assert (not (> (* 3 (- (+ k s) 1)) 1)))
(check-sat)

; 505. Positive probability after losing bad pairs and ineligible centers.
(reset)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(assert (and (> p 0) (>= q (/ p 2))))
(assert (not (> (- (* (/ 15 100) q) (* (/ 1 100) p) (* (/ 4 100) q)) 0)))
(check-sat)

; 506. A core second-moment bound leaves enough weight in the band.
(reset)
(set-logic QF_LRA)
(declare-const k Real)
(declare-const b Real)
(assert (and (>= k (/ 85 100)) (<= b (/ 1 8))))
(assert (not (>= (- k b) (/ 6 10))))
(check-sat)

; 506. Going back to the previously occupied time.
(reset)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const l Real)
(declare-const v Real)
(declare-const w Real)
(declare-const r Real)
(assert (and (> w 0) (<= w l) (<= l u) (<= v u) (>= v (- u (/ w 2)))
             (= r (- l (* 2 (- u v))))))
(assert (not (and (>= r 0) (<= r v) (>= (+ r w) l))))
(check-sat)

; 506. Assignment time and slopes.
(reset)
(set-logic QF_NRA)
(declare-const c Real)
(declare-const b Real)
(declare-const s Real)
(declare-const t Real)
(declare-const u Real)
(assert (and (> c 0) (> b 0) (> s (/ b 2)) (>= t 0) (<= t s)
             (<= u (* c b))))
(assert (not (and (< u (* 2 c s)) (<= (+ s t) (* 2 s)))))
(check-sat)

; 507. Comparison of a cross-group squared inner product.
(reset)
(set-logic QF_NRA)
(declare-const a Real)
(declare-const c Real)
(declare-const d Real)
(assert (and (<= 0 c) (<= c 1) (<= 0 d) (<= d 1)))
(assert (not (<= (* (+ a (* 2 c) (* 2 d)) (+ a (* 2 c) (* 2 d)))
                 (+ (* 3 a a) (* 12 c) (* 12 d)))))
(check-sat)

; 508. Internal distance dominates the noise standard deviation.
(reset)
(set-logic QF_NRA)
(declare-const q Real)
(assert (and (> q 0) (< q 1)))
(assert (not (>= (- 1 (* (- 1 q) (- 1 q))) q)))
(check-sat)
