// Notes 574–576. Rigorous lower sums for the trivariate Simes slack.
// Run through check_three_angles.py. Angle indices are in units pi/(2N).
// Intervals for other quantities use the fixed denominator S.
#ifdef NDEBUG
#error "The angle check requires assertions"
#endif
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <thread>
#include <vector>
using namespace std;
using I = int64_t;
static_assert(sizeof(I) == 8);
constexpr I S = 1 << 24, N = 1 << 13, K = 1 << 14, L = 16384, D = 100000000;
struct R {
    I a, b;
    R() = default;
    R(I x) : a(x), b(x) {}
    R(I l, I h) : a(l), b(h) { assert(l <= h); }
};
inline R operator+(R x, R y) {
    return {x.a + y.a, x.b + y.b};
}
inline R operator-(R x, R y) {
    return {x.a - y.b, x.b - y.a};
}
inline R operator-(R x) {
    return {-x.b, -x.a};
}
inline I dn(I x) {
    return x >= 0 ? x / S : -((-x + S - 1) / S);
}
inline I up(I x) {
    return -dn(-x);
}
inline R operator*(R x, R y) {
    I a = x.a * y.a, b = x.a * y.b, c = x.b * y.a, d = x.b * y.b;
    return {dn(min(min(a, b), min(c, d))), up(max(max(a, b), max(c, d)))};
}
inline R pos(R x, R y) {
    assert(x.a >= 0 && y.a >= 0);
    return {dn(x.a * y.a), up(x.b * y.b)};
}
inline R absr(R x) {
    return {max(I(0), max(x.a, -x.b)), max(x.b, -x.a)};
}
inline R sq(R x) {
    x = absr(x);
    return pos(x, x);
}
inline R reciprocalTwice(R x) {
    assert(x.a > 0);
    return {(S * S / 2) / x.b, 1 + (S * S / 2) / x.a};
}
// The hardware square root supplies a starting value only.
inline I isqrt(I x) {
    assert(0 <= x && x < (I(1) << 60));
    I q = sqrt(double(x));
    while (q * q > x)
        --q;
    while ((q + 1) * (q + 1) <= x)
        ++q;
    return q;
}
inline R root(R x) {
    assert(x.b >= 0);
    return {isqrt(max(I(0), x.a) * S), isqrt(x.b * S) + 1};
}
R cs[2 * N + 1];
I expv[8 * K + 1], cdf[8 * K + 1];
R level[L + 1], quantile[L + 1][3];
struct Job {
    int low, high;
    I a, b;
};
Job jobs[L];
int howmany;
R read() {
    I x;
    cin >> x;
    assert(cin);
    return {x, x + 1};
}
void load_tables() {
    I a, b, c, d;
    cin >> a >> b >> c >> d >> howmany;
    assert(howmany > 0 && howmany <= L);
    assert(a == S && b == 2 * N && c == K && d == D);
    cs[0] = S;
    cs[2 * N] = 0;
    for (int i = 1; i < 2 * N; i++)
        cs[i] = read();
    expv[0] = S;
    cdf[0] = S / 2;
    for (int i = 1; i <= 8 * K; i++) {
        expv[i] = read().a;
        cdf[i] = read().a;
    }
    assert(expv[8 * K] == 0 && cdf[8 * K] == S - 1);
    I last = D / 20;
    int start = N / 8, stop = 0;
    for (int i = 0; i < howmany; i++) {
        auto &j = jobs[i];
        cin >> j.low >> j.high >> j.a >> j.b;
        if (last == D * 9 / 10) {
            start = stop;
            last = D / 20;
        }
        if (last == D / 20)
            stop = j.high;
        assert(j.low == start && j.high == stop && stop > start && stop <= 13 * N / 16);
        assert(start % 256 == 0 && stop % 256 == 0);
        assert(j.a == last && j.b > last && j.b <= 9 * D / 10 && j.b - j.a <= D / 50);
        last = j.b;
        level[i] = {j.b * S / D, 1 + j.b * S / D};
        for (auto &q : quantile[i]) {
            q = read();
            assert(q.a > 0 && q.b < 3 * S);
        }
    }
    assert(last == 9 * D / 10 && stop == 13 * N / 16);
}
// Table index i gives cos(i*pi/(4N)).
R cosine(I i) {
    assert(0 <= i && i <= 4 * N);
    return i <= 2 * N ? cs[i] : -cs[4 * N - i];
}
inline R cosineHalf(R x) {
    return {cosine(x.b).a, cosine(x.a).b};
}
inline R sineHalf(R x) {
    assert(x.a >= 0 && x.b <= 4 * N);
    x = absr(x - 2 * N);
    return {cs[x.b].a, cs[x.a].b};
}
inline R twice(R x) {
    return x + x;
}
inline R exponential(R x) {
    x = absr(x);
    return {expv[min(8 * K, (x.b + S / K - 1) / (S / K))], 1 + expv[min(8 * K, x.a / (S / K))]};
}
// Lower bound for S*Phi(x/h). Zero lower scale is allowed for negative x.
inline I lowerPhi(I x, I h) {
    assert(h > 0 || (h == 0 && x < 0));
    if (x >= 0)
        return cdf[min(8 * K, (x * K) / h)];
    return h ? S - 1 - cdf[min(8 * K, (-x * K + h - 1) / h)] : 0;
}
struct Sig {
    R sig;
    R phi(R x) const {
        return {lowerPhi(x.a, x.a < 0 ? sig.a : sig.b),
                S - lowerPhi(-x.b, x.b > 0 ? sig.a : sig.b)};
    }
    R center(R w, R mu) const { return phi(w - mu) + phi(w + mu) - S; }
    R mass(int t, const R *z, R mu) const {
        mu = absr(mu);
        assert(t >= 0 && t <= 3);
        R v = 0;
        if (t == 0)
            v = center(z[2], mu);
        if (t == 1)
            v = center(z[1], mu) - center(z[2], mu);
        if (t == 2)
            v = center(z[0], mu) - center(z[1], mu);
        if (t == 3)
            v = center(z[0], mu) - center(z[2], mu);
        return {max(I(0), v.a), min(S, v.b)};
    }
};
struct Pair {
    R p, q;
};
struct Alpha {
    R al, z[3];
    Pair t[3][3];
    explicit Alpha(int i) : al(level[i]) {
        for (int j = 0; j < 3; j++)
            z[j] = quantile[i][j];
        for (int j = 0; j < 3; j++)
            for (int k = 0; k < 3; k++)
                t[j][k] = {z[j] + z[k], j == k ? R(0) : z[j] - z[k]};
    }
};
struct Edge {
    R sec, csc;
    Edge(R c) : sec(reciprocalTwice(cosineHalf(c))), csc(reciprocalTwice(sineHalf(c))) {}
    R weight(R l, R r) const { return pos(exponential(l * sec), exponential(r * csc)); }
    R diff(Pair t) const { return weight(t.p, t.q) - weight(t.q, t.p); }
};
// All derivatives multiplied by pi.
// The differentiated correlation is cos(C). The other two are cos(A), cos(B).
struct Deriv : Edge {
    const Alpha &al;
    R p, q;
    Sig sig;
    Deriv(const Alpha &al, R A, R B, R C, bool symmetric) : Edge(C), al(al) {
        R r = cosineHalf(twice(C)), s = cosineHalf(twice(A)), d = cosineHalf(twice(B));
        p = (s + d) * reciprocalTwice(S + r);
        q = (s - d) * reciprocalTwice(S - r);
        R i = twice(reciprocalTwice(sineHalf(twice(C))));
        if (symmetric) {
            // B=C
            p = S / 2 - (S - s) * reciprocalTwice(S + r);
            q = S / 2 - (S - s) * reciprocalTwice(S - r);
            sig.sig = root((S - s) * (2 * S - (S - s) * sq(i)));
        } else {
            R w = A + B + C;
            R v = w - twice(C), u = w - twice(A), t = w - twice(B);
            v.a = max(I(0), v.a);
            u.a = max(I(0), u.a);
            t.a = max(I(0), t.a);
            R h = pos(sineHalf(w), sineHalf(u));
            R j = pos(sineHalf(v), sineHalf(t));
            sig.sig = pos(twice(i), root(pos(h, j)));
        }
    }
    // Simultaneous sign reversal was already incorporated. If i != j,
    // include both threshold orders, using invariance under mu -> -mu.
    R pair(int i, int j, int kind) const {
        Pair t = al.t[i][j];
        R a = weight(t.p, t.q), b = weight(t.q, t.p);
        R m = pos(a, sig.mass(kind, al.z, p * t.p + q * t.q));
        R n = pos(b, sig.mass(kind, al.z, p * t.q + q * t.p));
        if (i != j) {
            m = m + pos(a, sig.mass(kind, al.z, p * t.p - q * t.q));
            n = n + pos(b, sig.mass(kind, al.z, p * t.q - q * t.p));
        }
        return n - m;
    }
    // Mixed differences of the acceptance indicator in order E,C,B,B+C.
    R value() const {
        return pair(0, 1, 0) + pair(0, 2, 1) + pair(1, 2, 2) - pair(1, 1, 0) - pair(2, 2, 3);
    }
};
// Compare both the grouped formula and the independent anchor against
// separate evaluations from the 64 acceptance indicators in Python.
void audit() {
    int n;
    cin >> n;
    assert(cin && n > 0);
    for (int t = 0; t < n; t++) {
        int j, a, b, c;
        I ref;
        cin >> j >> a >> b >> c >> ref;
        assert(cin && j >= 0 && j < howmany);
        Alpha al(j);
        R g = Deriv(al, a, b, c, false).value();
        assert(g.a <= ref && ref + 1 <= g.b);
        if (b == c) {
            R h = Deriv(al, a, b, c, true).value();
            assert(h.a <= ref && ref + 1 <= h.b);
        }
        if (a == N && b == N) {
            Edge e(c);
            R db = twice(e.diff(al.t[0][1])) - e.diff(al.t[1][1]);
            R tb = e.diff(al.t[0][2]) + e.diff(al.t[1][2]) - e.diff(al.t[2][2]);
            R h = -((S - al.al) * db + R(2 * al.al.a / 3, (2 * al.al.b + 2) / 3) * tb);
            assert(h.a <= ref && ref + 1 <= h.b);
        }
    }
    cout << "direct gradient comparisons " << n << endl;
}
constexpr I unit = 2 * N * S;
struct Stats {
    I base = 0, sym = 0, steps = 0, boxes = 0, leaves = 0, area2 = 0, margin = unit;
};
struct Solver {
    Alpha al;
    Stats st;
    static constexpr int first = 256, smallest = 32, mesh = 4;
    vector<I> ind;
    vector<vector<I>> sym;
    array<int, N + 1> lowB{};
    explicit Solver(int id) : al(id), ind(N + 1), sym(N + 1) {}
    // The slack below is measured in units of 1/(2*N*S).
    void independent() {
        R delta = S - al.al, t = {2 * al.al.a / 3, (2 * al.al.b + 2) / 3};
        I integral = 0;
        const int d = 4;
        for (int i = N; i > N / 8; i -= d) {
            Edge e({i - d, i});
            R db = twice(e.diff(al.t[0][1])) - e.diff(al.t[1][1]);
            R tb = e.diff(al.t[0][2]) + e.diff(al.t[1][2]) - e.diff(al.t[2][2]);
            integral += (delta * db + t * tb).a * d;
            ind[i - d] = integral;
            st.base++;
        }
    }
    // Cached lower bound at (a,b,b), obtained by moving from (a,N,N).
    I anchor(int a, int b) {
        assert(a % smallest == 0 && b % smallest == 0 && a <= b && b <= N);
        int d = min({mesh, smallest, 8});
        if (sym[a].empty()) {
            sym[a].resize(N / smallest + 1);
            sym[a][N / smallest] = ind[a];
            lowB[a] = N;
        }
        if (lowB[a] > b) {
            I u = sym[a][lowB[a] / smallest];
            for (int i = lowB[a]; i > b; i -= d) {
                R arg(i - d, i);
                R g = Deriv(al, a, arg, arg, true).value();
                u -= 2 * d * g.b;
                st.sym++;
                if ((i - d) % smallest == 0)
                    sym[a][(i - d) / smallest] = u;
            }
            lowB[a] = b;
        }
        return sym[a][b / smallest];
    }
    // Move B up to its upper endpoint, then A. Each positive part bounds
    // an increase in the slack relative to the initial point.
    I correction(R A, R B, R C) {
        auto ga = Deriv(al, B.b, C, A, false).value();
        auto gb = Deriv(al, A, C, B, false).value();
        return max(I(0), ga.b) * (A.b - A.a) + max(I(0), gb.b) * (B.b - B.a);
    }
    I target = 0;
    // Cover the sorted part of [a,a+w] x [b,b+w] and all admissible C.
    bool check(int a, int b, int w, int gran) {
        assert(N / 8 <= a && a <= b && b + w <= N && w >= smallest && gran >= mesh);
        st.boxes++;
        I A = a + w, B = b + w;
        R aa(a, A), bb(b, B);
        I u = anchor(A, B);
        I lim = min(A + B, 2 * N - b);
        I worst = 10 * S * N;
        bool refine_integral = false;
        // Walk along C in either direction. On every substep, both the
        // starting bound and its linear continuation bound all intermediate
        // values from below when we take their minimum.
        auto test = [&](R c, bool forward, I &d) -> bool {
            I bot = d;
            for (I t = 0; t < c.b - c.a; t += gran) {
                I p = forward ? c.a + t : max(c.a, c.b - t - gran);
                I q = forward ? min(c.b, p + gran) : c.b - t;
                R g = Deriv(al, A, B, {p, q}, false).value();
                d += (forward ? g.a : -g.b) * (q - p);
                st.steps++;
                bot = min(bot, d);
            }
            I corr = correction(aa, bb, c);
            I x = bot - corr - target;
            worst = min(worst, x);
            if (x <= 0 && (bot - target <= corr / 2 || w <= smallest))
                refine_integral = true;
            return x > 0;
        };
        I down = u;
        bool ok = true;
        for (I k = B; k > b && ok; k -= w)
            ok = test({max(I(b), k - w), k}, false, down);
        for (I k = B; k < lim && ok; k += w)
            ok = test({k, min(lim, k + w)}, true, u);
        if (ok) {
            assert(worst > 0);
            st.margin = min(st.margin, worst);
            st.area2 += (a == b ? 1 : 2) * w * w;
            st.leaves++;
            return true;
        }
        if (refine_integral && gran > mesh)
            return check(a, b, w, max(mesh, gran / 4));
        if (w > smallest) {
            bool all = true;
            int h = w / 2;
            for (int i : {a, a + h})
                for (int j : {b, b + h})
                    if (i <= j)
                        all = check(i, j, h, min(gran, h)) && all;
            return all;
        }
        return false;
    }
    void run(Job job) {
        independent();
        target = 1 + (job.b - job.a) * unit / D;
        for (int a = job.low; a < job.high; a += first)
            for (int b = a; b < N; b += first)
                if (!check(a, b, first, 128)) {
                    cerr << "Uncertified level " << job.b << "/" << D << " at " << a << " " << b
                         << endl;
                    abort();
                }
        // Twice the area of the region job.low <= A <= job.high, A <= B <= N.
        assert(st.area2 == (N - job.low) * (N - job.low) - (N - job.high) * (N - job.high));
    }
};
Stats stats[L];
int main() {
    load_tables();
    audit();
    atomic<int> next{howmany - 1};
    vector<thread> pool;
    for (int i = 0; i < 6; i++)
        pool.emplace_back([&] {
            while (true) {
                int j = next.fetch_sub(1);
                if (j < 0)
                    break;
                Solver s(j);
                s.run(jobs[j]);
                stats[j] = s.st;
            }
        });
    for (auto &t : pool)
        t.join();
    int first = 0;
    for (int j = 0; j < howmany; j++)
        if (jobs[j].b == 9 * D / 10) {
            Stats t;
            for (int i = first; i <= j; i++) {
                Stats m = stats[i];
                assert(m.leaves > 0 && m.margin > 0);
                t.base += m.base;
                t.sym += m.sym;
                t.steps += m.steps;
                t.boxes += m.boxes;
                t.leaves += m.leaves;
                t.margin = min(t.margin, m.margin);
            }
            cout << "A [" << jobs[j].low << "," << jobs[j].high << "] levels " << j + 1 - first
                 << " base " << t.base << " diagonal " << t.sym << " C " << t.steps
                 << " trials " << t.boxes << " leaves " << t.leaves
                 << " residual >= " << t.margin << "/" << unit << endl;
            first = j + 1;
        }
    assert(first == howmany);
    cout << "complete level partitions and sorted angle coverage verified" << endl;
}
