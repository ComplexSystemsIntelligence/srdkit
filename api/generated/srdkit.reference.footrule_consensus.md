> Footrule-optimal consensus ranking of the columns of a rank matrix. The ranking π minimizing Σ_jΣ_i |r_ij-π_i| is the optimal assignment of objects to positions with cost c_ip=Σ_j |r_ij-p| (Dwork, Kumar, Naor and Sivakumar…

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.reference.footrule_consensus.html

# srdkit.reference.footrule_consensus

srdkit.reference.footrule_consensus(*R*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/reference.html#footrule_consensus)

Footrule-optimal consensus ranking of the columns of a rank matrix.

The ranking $\pi$ minimizing $\sum_j\sum_i |r_{ij}-\pi_i|$ is the optimal assignment of objects to positions with cost $c_{ip}=\sum_j |r_{ij}-p|$ (Dwork, Kumar, Naor and Sivakumar, 2001); it is solved exactly by the Hungarian algorithm. Returns ranks `1..n`.

```
>>> footrule_consensus(np.array([[1, 1, 2], [2, 3, 1], [3, 2, 3]])).tolist()
[1.0, 2.0, 3.0]

```
