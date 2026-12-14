(set-logic QF_NRA)
; Negated local algebraic implications. No analytic or limit steps are encoded.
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

; 406: covariance of a residual pair before division by marginal scales
(push)
(assert (not (= (+ r (- (* a b)) (- (* b a)) (* a b)) (- r (* a b)))))
(check-sat)
(pop)

; 406: sensitivity of the normalised loading squared
(push)
(assert (not (= (- (* x x) (* v q)) (+ (* (- x q) (+ x q)) (* q (- q v))))))
(check-sat)
(pop)

; 407: shifted univariate density after completing the square
(push)
(assert (and (= (+ (* a a) (* s s)) 1)))
(assert (not (= (- (* s s x x) (* (- x (* a y)) (- x (* a y)))) (- (* s s y y) (* (- y (* a x)) (- y (* a x)))))))
(check-sat)
(pop)

; 407: two-dimensional covariance comparison
(push)
(assert (and (>= r 0)))
(assert (not (>= (- (+ (* x x) (* y y) (* (- 2) r x y)) (* (- 1 r) (+ (* x x) (* y y)))) 0)))
(check-sat)
(pop)

; 407: two-dimensional covariance comparison after a sign flip
(push)
(assert (and (>= r 0)))
(assert (not (>= (- (+ (* x x) (* y y) (* 2 r x y)) (* (- 1 r) (+ (* x x) (* y y)))) 0)))
(check-sat)
(pop)

; 408: separating differences at two times
(push)
(assert (not (= (- (* a b) (* c d)) (+ (* (- a c) d) (* c (- b d)) (* (- a c) (- b d))))))
(check-sat)
(pop)

; 408: mixed variation terms
(push)
(assert (not (= (+ (* a c) (* a d) (* b c) (* b d)) (* (+ a b) (+ c d)))))
(check-sat)
(pop)

; 409: retaining killed and surviving mass
(push)
(assert (not (= (+ (- a b) (- b c) (- c d) d) a)))
(check-sat)
(pop)

; 409: adding prefix and terminal probability
(push)
(assert (and (> h 1) (>= e 0) (>= p 0) (<= p 1) (>= j 0) (<= (+ (* (- h (* 3 e)) p) j x) (+ b u)) (<= (* h q) (+ x v))))
(assert (not (<= (+ (* h (+ p q)) j) (+ b u v (* 3 e)))))
(check-sat)
(pop)

; 410: removing a positive proportion
(push)
(assert (and (> h 1) (> d 0) (< d 1) (> e 0) (< e d)))
(assert (not (< (* h (- 1 d)) (- h e))))
(check-sat)
(pop)

; 410: tensor square after dropping a small row mass
(push)
(assert (and (>= a b) (>= b 0) (>= c d) (>= d 0) (<= a 1) (<= c 1)))
(assert (not (<= (- (* a c) (* b d)) (+ (- a b) (- c d)))))
(check-sat)
(pop)

; 411: probability cost when clearing a multiple hit
(push)
(assert (and (>= n 2)))
(assert (not (<= n (* n (- n 1)))))
(check-sat)
(pop)

; 412: resolvent identity with B=A-I, scalar eigenvalue form
(push)
(assert (and (= (* x (+ 1 y)) 1)))
(assert (not (= (- x 1) (+ (- y) (* y x y)))))
(check-sat)
(pop)

; 412: two directions inside a net cell have inner product at least 7/8
(push)
(assert (and (<= (- 2 (* 2 x)) 0.25)))
(assert (not (>= (* 8 x) 7)))
(check-sat)
(pop)

; 412: diffuse fourth tensor comparison, two pairs
(push)
(assert (and (> t 0) (>= x 0) (= x (* 3 t t)) (<= (* x x) (* c x))))
(assert (not (<= (* 3 t t) c)))
(check-sat)
(pop)

; 413: conditional variance identity
(push)
(assert (not (= (+ (- x y) (+ y z (* (- 2) w))) (+ x z (* (- 2) w)))))
(check-sat)
(pop)

; 413: conditional exponential product under a sign average
(push)
(assert (not (= (+ (* a b) (* a d) (* c b) (* c d)) (* (+ a c) (+ b d)))))
(check-sat)
(pop)

; 414: clipping errors when the comparison intensity is at most one
(push)
(assert (and (>= a 0) (<= a 1) (>= b 1)))
(assert (not (<= (- b 1) (- b a))))
(check-sat)
(pop)

; 414: unconditional variance after adding a ridge to the residual
(push)
(assert (not (= (+ p (* (- 1 d) (- 1 p)) d) (+ 1 (* d p)))))
(check-sat)
(pop)

; 415: total variance and the two common components
(push)
(assert (not (= (+ r (- q r) (- 1 q)) 1)))
(check-sat)
(pop)

; 415: square-root rationalisation
(push)
(assert (not (= (* (- x y) (+ x y)) (- (* x x) (* y y)))))
(check-sat)
(pop)

; 415: positivity of f second derivative after removing denominators
(push)
(assert (and (> h 1) (>= v 0) (>= e (+ 1 v))))
(assert (not (> (- (* h h e) 1 v) 0)))
(check-sat)
(pop)

; 415: derivative of limiting probability after dividing by phi(d)
(push)
(assert (and (= (* a h) 1)))
(assert (not (= (+ (* (- 2) x) (* a t (+ (* h (+ 1 y) (- x 1)) (* h (- 1 y) (+ x 1))))) (* 2 (- (* (- t 1) x) (* t y))))))
(check-sat)
(pop)

; 415: centred graph overlap summed over y
(push)
(assert (not (= (+ (* p p k) (* (- 2) p p) (* p p)) (* p p (- k 1)))))
(check-sat)
(pop)
