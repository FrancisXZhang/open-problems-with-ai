; Refute the negation of five elementary implications in the paper.
; Expected output is exactly five lines, each unsat.
(set-logic QF_NRA)
(declare-const a Real)
(declare-const b Real)
(declare-const u Real)
(declare-const v Real)
(declare-const w Real)
(declare-const M Real)
(define-fun sq ((x Real)) Real (* x x))

; Section 6, b is the second critical value and a the correlation.
(push)
(assert (and (> a 0.5) (> b 2.23) (>= u 0) (= (+ (sq a) (sq u)) 1) (< (* b u) 0.16)))
(assert (or (<= a 0.95) (>= (* b u) (* 0.17 a))))
(check-sat)
(pop)

; Section 8, the corner identity after multiplying by b-a.
(push)
(assert (distinct (+ (* (- b a) (- (* a (sq u)) (* b (sq v)))) (sq (- (* a u) (* b v))))
                  (* a b (sq (- u v)))))
(check-sat)
(pop)

; Section 8, the sign at an ordinary same-threshold minimum of two profiles.
(push)
(assert (and (> a 0) (< b 0) (> (* a b (sq (- u v))) 0)))
(check-sat)
(pop)

; Section 8, a lower bound for a local minimum of the envelope.
(push)
(assert (and (< a 0) (> b 0) (or (<= (- a) M) (<= b M)) (<= (sq (- u v)) (sq w))))
(assert (< (* a b (sq (- u v))) (- (* M (sq w) (- b a)))))
(check-sat)
(pop)

; Section 11, Bonferroni loss. u = delta, v = sin D, w = pair count.
(push)
(assert (and (> u 0) (<= u 0.01) (> v 0) (> w 0) (> (* 2 b v) (* 0.013 w))))
(assert (<= (* 2 u b v) (* w u u)))
(check-sat)
(pop)
(exit)
