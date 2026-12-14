(set-logic QF_NRA)
; Only local algebra, with each conclusion negated. No Gaussian or asymptotic argument is encoded.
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

; 429. Derivative bound in a cone, u squared equals 1+x
(push)
(assert (and (>= x 0) (>= u 1) (= (* u u) (+ 1 x)) (<= (* v v) (* x x))))
(assert (not (<= (* v v) (* u u u u u))))
(check-sat)
(pop)

; 429. Gradient term on the same cone
(push)
(assert (and (>= x 0) (>= u 1) (= (* u u) (+ 1 x)) (<= v x)))
(assert (not (<= v (* u u u))))
(check-sat)
(pop)

; 429. A jump in the gradient numerator
(push)
(assert (and (= a (+ x y)) (>= y 0) (>= x 0) (<= (* v v) (* x x)) (<= (* w w) (* y y))))
(assert (not (<= (* (+ v w) (+ v w)) (* a a))))
(check-sat)
(pop)

; 429. One-pair integrated budget with smaller mass y
(push)
(assert (and (>= x y) (>= y 0) (>= t 0) (<= (* x t) r)))
(assert (not (<= (* t x y) (* r y))))
(check-sat)
(pop)

; 429. Large moment branch, m = normalized squared gradient
(push)
(assert (and (>= m 0) (<= m 1) (>= r 0) (> m (* 2 r)) (<= m (+ r n))))
(assert (not (<= (* m m m m m m m m m m) (* 2 n))))
(check-sat)
(pop)

; 430. Conditional Gaussian square completion
(push)
(assert (and (= (+ (* b b) (* s s)) 1)))
(assert (not (= (+ (* s s x x) (* (- z (* b x)) (- z (* b x)))) (+ (* s s z z) (* (- x (* b z)) (- x (* b z)))))))
(check-sat)
(pop)

; 430. Mixed derivative after shifting x
(push)
(assert (and (= x (+ (* b z) (* s n))) (= (+ (* b b) (* s s)) 1)))
(assert (not (= (- (* s s r) (- z (* b x))) (+ (* s s (- r z)) (* b s n)))))
(check-sat)
(pop)

; 430. A ratio of hazard squares on a block
(push)
(assert (and (>= a 2) (>= c a) (<= t (* 2 a)) (<= u (* 2 (+ 1 t)))))
(assert (not (<= u (* 5 c))))
(check-sat)
(pop)

; 431. Payment of the chosen score
(push)
(assert (and (>= u (- h (* 3 e h))) (>= h 0) (<= d e) (>= (+ x c) (- u (* d h)))))
(assert (not (>= x (- h (* 4 e h) c))))
(check-sat)
(pop)

; 431. Positive denominator
(push)
(assert (and (> h 0) (> e 0) (< c (- h (* 5 e h))) (= l (- h (* 4 e h)))))
(assert (not (> (- l c) (* e h))))
(check-sat)
(pop)

; 431. Downward change of a maximum of clipped functions
(push)
(assert (and (>= d 0) (<= (- x a) d) (<= (- y b) d)))
(assert (not (<= (- (ite (> x y) x y) (ite (> a b) a b)) d)))
(check-sat)
(pop)

; 432. Cost of a displacement between positive denominators
(push)
(assert (and (> a 0) (>= x a) (>= y a) (>= d 0) (<= (- y x) d)))
(assert (not (<= (* (- y x) a a) (* d x y))))
(check-sat)
(pop)

; 432. Moving the denominator when the score is larger
(push)
(assert (and (>= d 0) (>= u 0) (>= v 0) (<= (- u v) d)))
(assert (not (<= (- (- l v) (- l u)) d)))
(check-sat)
(pop)

; 432. Noise and displacement, s squared is 1-b squared
(push)
(assert (and (>= b 0) (<= b 1) (= (* s s) (- 1 (* b b)))))
(assert (not (and (<= (- 1 b) (* s s)) (<= (* s s) (* 2 (- 1 b))))))
(check-sat)
(pop)

; 433. Fractional continuation under the precheck
(push)
(assert (and (>= a 0) (>= c 0) (< (+ a c) k) (< k l) (= a (* p (- l c)))))
(assert (not (and (>= p 0) (< p 1))))
(check-sat)
(pop)

; 433. Accounting identity for a fractional stop
(push)
(assert (and (>= p 0) (<= k l) (= a (* p (- l c)))))
(assert (not (<= (+ (* p k) (* (- 1 p) f)) (+ b f (- a b) (* p (- c f))))))
(check-sat)
(pop)

; 433. Reverse telescoping for two genuine tests
(push)
(assert (and (>= a 0)))
(assert (not (= (- (* (- 1 p) (- 1 q)) (* (- 1 a) (- 1 b))) (+ (* (- a p) (- 1 q)) (* (- 1 a) (- b q))))))
(check-sat)
(pop)

; 433. Boundary crossing after small errors
(push)
(assert (and (> h 0) (> e 0) (< e (/ 1 10)) (>= x 0) (>= c 0) (>= (+ (* (+ 1 (/ e 4)) x) c (* h (/ e 4))) (* (- 1 e) h))))
(assert (not (>= (+ x c) (* (- 1 (* 2 e)) h))))
(check-sat)
(pop)

; 434. Degree from near orthogonality
(push)
(assert (and (> n 0) (> x 0) (>= d 0) (<= (* 2 d) x) (<= (* n n x) (+ n (* n (- n 1) d)))))
(assert (not (<= (* n x) 2)))
(check-sat)
(pop)

; 434. One large coordinate and a diffuse remainder
(push)
(assert (and (> h 1) (>= w 0) (= (+ w b) 1) (= (* x (- h b)) w)))
(assert (not (= (+ (* x h) (* (- 1 x) b)) 1)))
(check-sat)
(pop)

; 435. Average survival gives many nonempty sections
(push)
(assert (and (>= u (* 2 p)) (<= u (+ q (* (- 1 q) p))) (>= p 0) (>= q 0)))
(assert (not (>= q p)))
(check-sat)
(pop)

; 436. Bounding the retained mass through a likelihood ratio
(push)
(assert (and (>= m (/ 1 2)) (>= x 0) (>= a 0) (>= (* x (+ 1 a)) (* m m))))
(assert (not (>= (* 4 x (+ 1 a)) 1)))
(check-sat)
(pop)

; 436. Lower bound after keeping rows of bounded mass
(push)
(assert (and (>= a 0) (>= b 0) (>= c a) (>= c b)))
(assert (not (<= (* (+ 1 a) (+ 1 b)) (* (+ 1 c) (+ 1 c)))))
(check-sat)
(pop)
