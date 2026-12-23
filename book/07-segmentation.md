# 7 Segmentation

> SRD summarizes a whole ranking in one number. Two questions ask for more structure.

Source: https://complexsystemsintelligence.github.io/srdkit/book/07-segmentation.html

## Chapter 7
Segmentation

SRD summarizes a whole ranking in one number. Two questions ask for more structure. When the same objects are ranked again and again — league tables, yearly indicators, process states — the sequence of rankings may switch between stable regimes, and we want to find the switches. When a method agrees with the reference only in part of the range, we want to know where it departs. Both are segmentation problems with an SRD-based cost, and both are solved exactly by dynamic programming. The tools of this chapter are new.

### 7.1 Optimal partitions

Both problems split an ordered sequence 1,…,T into K contiguous segments so that the sum of segment costs C(a,b) is minimal. Bellman’s optimal-partition recursion [[81](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@bellman:1961:segments)]

| Fk(b)=min⁡a<b[Fk−1(a)+C(a,b)],F0(0)=0, | (7.1) |
|---|---|

finds the exact optimum with O(KT2) segment evaluations (optimal_partition in srdkit.segmentation). Everything depends on a cost that is meaningful and cheap to evaluate.

### 7.2 Regimes of a ranking sequence

Let r(1),…,r(T) be rankings of the same n objects at consecutive times. A segment is homogeneous if its rankings are close to a common centre, so its cost is the summed footrule distance from the best centre:

| C(a,b)=min⁡π∑t=a+1b∑i=1n\|ri(t)−πi\|, | (7.2) |
|---|---|

where π runs over the permutations. The minimizer is the footrule-optimal consensus of the segment, which is an assignment problem: placing object i at position p costs ∑ ⁡t |ri(t)−p| [[35](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@dwork:2001:rankagg)]. Because these costs are differences of prefix sums over t, the cost matrix of any segment is available in O(n2) time and every segment needs one Hungarian solve [[36](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@kuhn:1955:hungarian)]. The number of segments is chosen by a permutation test: the time order is shuffled and the cost reduction of an additional segment is compared with its permutation distribution; the user can also fix K. change_score is a quick exploratory profile, the SRD between the consensus rankings of the windows before and after every time point.

```
seq, centers = sk.datasets.make_ranking_sequence(T=60, n=12, change_points=(22, 41), theta=1.2, random_state=5,
                                                return_centers=True)
seg = sk.segment_rankings(seq.to_numpy(), n_perm=19, random_state=0)
print("segments:", seg.n_segments, "change points:", seg.change_points)
print("within-segment SRD:", seg.within_srd.round(3).to_dict())
print(seg.cost_curve.round(1).to_dict())

```

![Figure 7.1](https://complexsystemsintelligence.github.io/srdkit/book/figures/06_segmentation/plot_01_ranking_regimes_1.png)

Figure 7.1. A simulated sequence of 60 rankings of twelve objects drawn around three different centres (Mallows-type concentration𝜃=1.2). Top: the ranks of the objects over time with the detected change points. Bottom: the change score with window 6.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/06_segmentation/plot_01_ranking_regimes.ipynb)[Example `plot_01_ranking_regimes.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/06_segmentation/plot_01_ranking_regimes.html)

The simulated sequences are drawn from a Mallows-type model around a centre ranking [[50](https://complexsystemsintelligence.github.io/srdkit/book/bibliography.html#cite.0@mallows:1957:ranking)] (datasets.make_ranking_sequence); the concentration 𝜃 controls how clearly the regimes stand out, and the parameter study of the example shows the change points becoming harder to find as 𝜃 decreases.

### 7.3 Where does a method fail?

A method may follow the reference well for small values and fail for large ones — a saturating sensor, a calibration valid only in a range, a model extrapolating badly. Sorting the objects by the reference turns the contributions |rij−qi| of a solution into a signal along the range. Its optimal piecewise-constant segmentation with the within-segment sum of squares as cost (displacement_segmentation) finds the parts of the range in which the method behaves differently, and the sliding-window SRD (local_srd_profile) — the solution and the reference re-ranked inside every window of consecutive objects and the scaled SRD computed there — shows the local agreement continuously; random rankings give about two thirds.

```
rng = np.random.default_rng(1)
t = np.sort(rng.uniform(0, 10, 60))
X = pd.DataFrame({"linear": t + rng.normal(0, 0.4, 60),
                  "saturating": np.minimum(t, 6) + rng.normal(0, 0.4, 60),
                  "noisy": t + rng.normal(0, 1.5, 60)})
prof = sk.local_srd_profile(X, reference=t, window=12, step=2)
seg = sk.displacement_segmentation(X, "saturating", reference=t, n_segments=2)
print(seg.round(3))

```

![Figure 7.2](https://complexsystemsintelligence.github.io/srdkit/book/figures/06_segmentation/plot_02_local_agreement_1.png)

Figure 7.2. Three simulated methods against a reference of 60 objects; one saturates above 6. Left: sliding-window scaled SRD (window 12); the dashed line marks the expected value of random rankings, two thirds. Right: contributions of the saturating method along the reference and the two optimal segments.

[Open in Colab](https://colab.research.google.com/github/ComplexSystemsIntelligence/srdkit/blob/gh-pages/notebooks/auto_examples/06_segmentation/plot_02_local_agreement.ipynb)[Example `plot_02_local_agreement.py` in the gallery](https://complexsystemsintelligence.github.io/srdkit/auto_examples/06_segmentation/plot_02_local_agreement.html)

In a nutshell: Segmentation

Optimal partitions by dynamic programming give exact segmentations for any additive cost. For ranking sequences the cost of a segment is the summed SRD from its footrule-optimal consensus, an assignment problem evaluated from prefix sums; a permutation test chooses the number of regimes. For a single solution, the contributions sorted by the reference form a signal whose segmentation and sliding-window SRD show where in the range the solution departs from the reference.
