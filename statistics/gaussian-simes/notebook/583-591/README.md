**English**　|　[中文](README.zh-CN.md)

# 583–591 · When projection changes the decision

[English proof](proof.md) · [Reproduction](../../REPRODUCE.md)

**Geometric result.** Draw an edge for each pair of nonzero correlation. Take distinct Gaussian directions with equal weights. If the graph has an edge and no triangles, there is a coordinate such that conditioning it to be zero and then standardizing the remaining projections changes acceptance to rejection with positive probability. The remaining thresholds are $k/m$. The same conclusion holds for any nonempty graph of maximum degree at most three.

**Conditional consequence.** Suppose the Simes inequality holds for arbitrary correlation matrices at the two lower counts $n=m-1,m-2$, each at the single level $n/m$. Then the full $m$-test inequality holds near level one for triangle-free graphs and a neighbourhood of them. This uses no classification of equality in the lower-dimensional problems. The general conjecture remains open here.

In a [four-test example](proof.md) the conditional decision changes with probability about 9.77%. [Note 583](583-projection-equality.md) gives the calculation.

| Notes | Topic |
| --- | --- |
| [583](583-projection-equality.md) · [584](584-missing-directions.md) | Equality and rank constraints |
| [585](585-projection-alternative.md) · [586](586-forced-singletons.md) | Moving along a segment and testing singletons |
| [587](587-triangle-free.md) | Orthogonal neighbours for large counts |
| [588](588-three-neighbours.md) · [589](589-cubic-projection.md) | At most three neighbours |
| [590](590-all-triangle-free.md) | All triangle-free graphs |
| [591](591-high-alternative.md) | Reduction and restrictions on possible counterexamples |

From the [project directory](../../) with Python 3.10+ and python-flint 0.9.0, keep assertions enabled and run the following command.

~~~sh
python3 -B replay.py --projection-graph
~~~

[Arb output](../results/projection-graph-checks.txt) · [Integer interval output](../results/projection-graph-audit.txt) · Computer-assisted proof draft awaiting independent review.
