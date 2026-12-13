(set-logic QF_NRA)
; Z3 checks the negation of each local algebraic implication.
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

; 341. Variance of the quantile parameter along the line
(push)
(assert (and (>= x y) (>= y 0) (> l 0) (>= (+ x y) l) (<= (- (* x x) (* y y)) (* 2 u))))
(assert (not (<= (* l (- x y)) (* 2 u))))
(check-sat)
(pop)

; 341. Control of the Neumann series
(push)
(assert (and (>= d 0) (<= (* 16 d) 1)))
(assert (not (and (> (- 1 d) 0) (>= (- 1 d) (* 8 d)))))
(check-sat)
(pop)

; 342. Mean of each pairing when k is even
(push)
(assert (and (> k 1) (>= m 0) (= (* (- k 1) y) m)))
(assert (not (>= (* k y) m)))
(check-sat)
(pop)

; 342. Quadratic loss per edge in a matching
(push)
(assert (and (>= a 0) (>= b 0) (>= c 0)))
(assert (not (<= (* (+ a b c) (+ a b c)) (* 3 (+ (* a a) (* b b) (* c c))))))
(check-sat)
(pop)

; 343. Losing at most eta in the factorial estimate, q represents exp(eta)
(push)
(assert (and (> y 0) (> h 0) (> j h) (>= y j) (> q 1) (>= (* (- j h) q) j)))
(assert (not (>= (* (- y h) q) y)))
(check-sat)
(pop)

; 343. Geometric tail ratio after scaling by the cutoff
(push)
(assert (and (> t 0) (> k 0) (>= j k) (<= (* 16 t) k)))
(assert (not (<= (* 12 t) j)))
(check-sat)
(pop)

; 345. Exponent on exceptional edges, B at least 300 A
(push)
(assert (and (> a 0) (>= b (* 300 a))))
(assert (not (>= (- b a) (* 6 32 a))))
(check-sat)
(pop)

; 345. Two disjoint edges after charging shared endpoints
(push)
(assert (and (> n 0) (>= e (* 4 n))))
(assert (not (>= (* 2 e (- e (* 2 n))) (* e e))))
(check-sat)
(pop)

; 345. Counting excluded high degree vertices
(push)
(assert (and (> h 0) (> y 0) (> a 0) (>= n 0) (<= (* 2 h e) (* a a y y)) (<= (* n a y) (* 2 h e))))
(assert (not (<= n (* a y))))
(check-sat)
(pop)

; 345. Choices after at most H exclusions of neighborhoods
(push)
(assert (and (> a 0) (> h 0) (<= h (* a y)) (<= (* h d) (* a y))))
(assert (not (>= (- y (* a y) (* h (+ 1 d))) (* (- 1 (* 3 a)) y))))
(check-sat)
(pop)

; 345. (1-3 eta)^(-1) at most 1+5 eta
(push)
(assert (and (>= a 0) (<= (* 20 a) 1)))
(assert (not (>= (* (- 1 (* 3 a)) (+ 1 (* 5 a))) 1)))
(check-sat)
(pop)

; 346. Conditional variance after conditioning on the triple
(push)
(assert (and (>= d 0) (<= (* 100 d) 3) (>= (* 98 v) (- 98 (* 100 d d)))))
(assert (not (>= (* 2 v) 1)))
(check-sat)
(pop)

; 346. Triangle term estimate
(push)
(assert (and (>= x 0) (>= y 0) (>= z 0)))
(assert (not (<= (* 2 x y z) (* (+ (* x x) (* y y)) z))))
(check-sat)
(pop)

; 346. PSD row estimate in the larger regime
(push)
(assert (and (>= u w) (>= w 0) (<= (* x x) (+ w u))))
(assert (not (<= (* x x) (* 2 u))))
(check-sat)
(pop)

; 346. Cauchy row estimate in the smaller regime
(push)
(assert (and (> m 0) (>= u 0) (<= (* m u) 1) (<= (* x x) (* m u u))))
(assert (not (<= (* x x) u)))
(check-sat)
(pop)

; 346. Negative powers after using v at most L^(-24)
(push)
(assert (not (and (< (- 4 (* 24 5)) 0) (< (- (* 3 16) (* 24 7)) 0))))
(check-sat)
(pop)

; 347. Improved threshold density under a sign choice
(push)
(assert (and (>= b s) (>= x b) (> s 0) (<= x (* 2 s)) (>= r 0) (<= (* 100 r) 1)))
(assert (not (>= (- (* 2 b r x) (* r r (+ (* b b) (* x x)))) (* b r x (- 1 (* r r))))))
(check-sat)
(pop)

; 347. Cubic power of the quantile scale
(push)
(assert (and (>= b s) (>= x b) (> s 0) (>= t 0) (>= f (* b t)) (>= r 0)))
(assert (not (>= (* r f b r x) (* r r s s s t))))
(check-sat)
(pop)

; 348. Enlargement of the complex radius when active
(push)
(assert (and (> l 0) (> k 0) (<= k (* c l)) (> c 0) (> m 0) (= (* 32 c r m) k)))
(assert (not (<= (* 32 r m) l)))
(check-sat)
(pop)

; 348. Extra exponential moment for the square weighted sum
(push)
(assert (and (>= d 2) (>= (* x (+ d 6)) 1) (> t 0) (>= g (* (+ d 6) (+ k (* 50 t))))))
(assert (not (>= (* (- g (* (+ d 6) k)) x) (* 50 t))))
(check-sat)
(pop)

; 349. Passing from the log m moment to the log(m/alpha) moment
(push)
(assert (and (> x 0) (<= y (* 11 x)) (> w 0) (> h 0) (<= z (* 2 w)) (> z 0) (>= b (* 22 h))))
(assert (not (<= (* y z h) (* b x w))))
(check-sat)
(pop)

; 349. Fixed small level cutoff powers
(push)
(assert (and (>= k 3)))
(assert (not (and (> (- (* 4 k) 10) 0) (> (* 4 24) (* 5 11)))))
(check-sat)
(pop)
