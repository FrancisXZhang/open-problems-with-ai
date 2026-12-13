(set-logic QF_NRA)
; Each check asks Z3 to disprove the stated local implication.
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

; 355. Singleton powers versus collision count
(push)
(assert (and (>= p 0) (>= l 0) (>= d l) (<= (- (* 2 d) l) p)))
(assert (not (>= (+ (* 2 (- p d)) l) p)))
(check-sat)
(pop)

; 355. Two equal labels averaged after adding independent noise
(push)
(assert (and (> b 0) (< b 1) (= s (- 1 (* b b)))))
(assert (not (>= (* 2 s) (* (- 1 b) (+ 1 (* b b))))))
(check-sat)
(pop)

; 355. Small time analytic radius with X at most T to the one tenth
(push)
(assert (not (< (+ (/ 1 10) (/ 1 4) (/ 1 2)) 1)))
(check-sat)
(pop)

; 355. Derivatives of exponential of quadratic form
(push)
(assert (and (>= n 0) (>= k 0) (= p (+ n (* 2 k)))))
(assert (not (= (+ (* n u) (* k 2 u)) (* p u))))
(check-sat)
(pop)

; 356. Grid-neighbor penalty using exp(-e) >= 1-e
(push)
(assert (and (> h 1) (> d 0) (<= (* 2 e) d) (>= x (* (- 1 e) h)) (<= y (* (- 1 d) h))))
(assert (not (>= (* 2 (- x y)) (* d h))))
(check-sat)
(pop)

; 356. One point on the Gaussian quantile chord
(push)
(assert (and (> h 1) (<= u h) (= (* 4 (- b 1)) (- h 1)) (= (* 4 (- c 1)) (* 3 (- h 1)))))
(assert (not (>= (* 3 c) (+ b (* 2 u)))))
(check-sat)
(pop)

; 356. Quantile exponents and union bound
(push)
(assert (not (and (< (/ 36 200) (/ 1 4)) (> (/ 9 200) (/ 1 25)) (< (- 3 (/ 1000000 8000)) (- 10)))))
(check-sat)
(pop)

; 356. Per-label occupancy when h_e squared is at most k
(push)
(assert (and (> k 0) (> h 0) (>= k (* h h)) (= (* n h) k)))
(assert (not (>= (* n n) k)))
(check-sat)
(pop)

; 357. Prefix decomposition when scores exceed the smooth threshold
(push)
(assert (and (>= s 0) (>= v s) (>= u (+ (* h s) g (- e))) (>= w (+ u d (* h (- v s)) (- f)))))
(assert (not (>= w (- (+ (* h v) g d) (+ e f)))))
(check-sat)
(pop)

; 357. Saturation after taking a tenth root
(push)
(assert (and (> x 0) (> y 0) (<= x y) (= b (* x x x x x x x x x x)) (= d (* y y y y y y y y y y))))
(assert (not (<= b d)))
(check-sat)
(pop)

; 357. Derivative after isolating a minus q
(push)
(assert (and (>= d 0) (>= t 1) (>= c 0) (<= c t) (>= (* t d) (* c (- a d u)))))
(assert (not (>= (* 2 t d) (* c (- a u)))))
(check-sat)
(pop)

; 357. Gain after ignoring exceptional labels
(push)
(assert (and (> h 1) (>= p 0) (>= g (- (* h p) e)) (<= (* 4 b) (* (- h 1) p))))
(assert (not (>= (* 4 (+ (- g p b) e)) (* 3 (- h 1) p))))
(check-sat)
(pop)

; 357. Last window and drift exponents
(push)
(assert (not (and (> (/ 1000000 32000) 20) (< (/ 3 32000) (/ 1 8000)))))
(check-sat)
(pop)

; 357. Terminal score on the last hit
(push)
(assert (and (> h 1) (> x 0) (<= d x) (>= m (* (- 1 d) h)) (>= b (- m x x))))
(assert (not (>= b (* h (- 1 (* 3 x))))))
(check-sat)
(pop)

; 357. Extending the quantile by concavity
(push)
(assert (and (< a b) (< b c) (>= (* (- c a) y) (+ (* (- c b) x) (* (- b a) z)))))
(assert (not (<= (* (- b a) (- z y)) (* (- c b) (- y x)))))
(check-sat)
(pop)

; 358. Dilution leaves room for two forced labels
(push)
(assert (and (> h 1) (>= k 3) (>= d 0) (<= (* e 64 h) (- h 1)) (>= (* k (- h 1)) (* 128 h)) (= (* 16 d) (+ 1 (* 15 h)))))
(assert (not (<= (* (+ 1 e) k d) (* (- k 2) h))))
(check-sat)
(pop)

; 358. Paired regression along column i
(push)
(assert (and (= x (- b (* a c))) (= y (- c (* a b)))))
(assert (not (= (+ x (* a y)) (* b (- 1 (* a a))))))
(check-sat)
(pop)

; 358. Four-label powers from two Cauchy inequalities
(push)
(assert (and (>= x 0) (>= y 0) (<= (* x x) y) (<= (* y y) z)))
(assert (not (<= (* x x x x) z)))
(check-sat)
(pop)

; 359. Loss from a convex section of the projection line
(push)
(assert (and (> x 0) (>= y x) (> a 0) (>= b a) (>= (* y a) (+ (* (- y x) c) (* x b)))))
(assert (not (<= (* y (- b a)) (* (- y x) (- b c)))))
(check-sat)
(pop)

; 359. Removing the reference integral below both caps
(push)
(assert (and (<= q k) (<= r k) (= u (ite (> q k) q x)) (= v (ite (> r k) r y))))
(assert (not (= (- (- u x) (- v y)) 0)))
(check-sat)
(pop)

; 360. Absorbing the large-J terms
(push)
(assert (not (and (< (+ (/ 2 1000) (/ 1 1000)) (/ 1 100)) (< (+ (/ 1 2000) (/ 1 1000)) (/ 1 4)) (< (+ (/ 1 4) (/ 3 32000)) (/ 99 100)))))
(check-sat)
(pop)

; 360. Grid rank lower cap and fixed-order factorial tail
(push)
(assert (not (and (> (- (/ 1 8) (/ 6 100)) 0) (> (- (/ 498 100) 1) 0) (< (+ 2 (/ 1 1000) (- (/ 39998 2000))) 0))))
(check-sat)
(pop)

; 360. Combining the stopping and early comparisons
(push)
(assert (and (> h 1) (= (* a h) 1) (>= x (* h p (+ 1 g))) (>= b (- (* a x) e)) (<= f (+ s p (- b) d))))
(assert (not (<= f (+ s (- (* p g)) e d))))
(check-sat)
(pop)

; 361. Small second moment via Cauchy
(push)
(assert (and (> d 0) (>= b 0) (>= x 0) (<= b (* d x)) (<= (* x x) (* m v))))
(assert (not (<= (* b b) (* d d m v))))
(check-sat)
(pop)
