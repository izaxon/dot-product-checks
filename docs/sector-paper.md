# Can a wave build its own checkerboard?

**A two-source criterion for real amplitudes on switching networks**

Research note for review · 21 December 2026 · dot-product-checks

**Abstract.** When can one signed real amplitude per site reproduce the intensities of a complex wave? For a prescribed sequence of real hopping matrices with a common on-site term, we show that a continuous signed response to arbitrary real one- and two-site inputs exists exactly when the union of the active graphs is bipartite, allowing a fixed choice of source phases. The necessity proof permits nonlinear responses. One local exchange used in our model violates the criterion, even when both graphs separately admit a real code. We give a quantitative short-time bound. For the separate problem of representing the wave that drives the exchanges, an invariant rules out exact capture from almost every random start in the tested ensemble.

![Adjacency matrix and complex field for one stored state](sector-witness.svg)

**Figure 1.** A stored 256-site example, seed 280004 at time 192.5. Left, each undirected edge appears twice. Right, each site is one point in the complex plane. Group A (circles) should lie on the horizontal line and group B (squares) on the vertical. A common rotation minimizes the sum of squared perpendicular distances. The network passes the graph test perfectly. The field fails the phase test.

### Why there are two questions

A fixed network can carry a specially prepared wave using only one real coordinate per site. This is the familiar bipartite representation [1]. A wave already evolving on the network may have a second independent component. We distinguish the capacity to carry a family of fresh probes from the compressibility of the field that produced the network.

We test exact site-resolved intensities throughout a time interval. A single terminal screen, sums over pixels and approximate fringe contrast are weaker observations. We make no priority claim. The proofs, stored witness and reproducibility instructions are supplied for scrutiny.

## 1. When do two-source intensities suffice?

Let $B(t)$ be a finite piecewise constant sequence of real symmetric matrices of order $n\ge 2$ with zero diagonal. Each piece lasts a positive time. After removing a common on-site phase, let $\dot U=iB(t)U$ and $U(0)=I$. The support of a piece has an edge for every nonzero off-diagonal entry. For a fixed diagonal source mask $D$ with entries $e^{i\theta_j}$, the target at detector $i$ is

$$
p_i(t,x)=|(U(t)Dx)_i|^2.
$$

Use all real unit inputs $x$ supported on at most two sites, including both signs. A signed response $f_i$ is continuous in time and input, starts at $f_i(0,x)=x_i$, and must satisfy $f_i(t,x)^2=p_i(t,x)$. The same prescribed graph history is used for every input.

**Theorem 1.** For a given mask, such responses exist if and only if the two phases on every edge ever active differ by $\pi/2$ modulo $\pi$. Consequently some mask works exactly when the union of the supports is bipartite. In the positive case a local linear rule suffices.

**Proof.** Fix a row $c$ of $UD$ and a time. Suppose for some $k$ with $c_k\ne0$ the two values at $e_k$ and $-e_k$ have opposite signs. On the unit circle of inputs on sites $k,j$, continuity forces a zero. Thus $c_k x_k+c_j x_j=0$ for some real unit pair. This puts every $c_j$ on the same real line in the complex plane as $c_k$. On each such circle the zero set is exactly two antipodal points. The signs on the two open arcs are opposite. Hence the same sign reversal holds at every other active basis direction.

The times with such a witness form an open set by continuity. They form a closed set too. At a limit time choose any nonzero entry of the unit row. It stays nonzero nearby, so the preceding conclusion applies to this same entry along the approaching sequence. Opposite signs survive the limit. Time zero provides a witness. Thus each row lies on a real line at every time.

Locally write $UD=P R$ with $P$ diagonal unitary and $R$ real orthogonal. A nonzero entry in each row gives a smooth phase on the interior of a piece. Differentiating gives

$$
\dot R R^T=P^*iBP-P^*\dot P.
$$

The left side is skew-symmetric. Its zero diagonal forces $P^*\dot P=0$. Row lines persist across changes by continuity. They are the original axes modulo signs. The off-diagonal terms are real precisely for the stated edge condition. Conversely $D^*iBD$ is then real skew-symmetric, so its real evolution gives the required amplitudes. Parity along paths gives the union criterion. $\square$

![Paths before and after the exchange and the triangle in the union](sector-switch.svg)

**Figure 2.** Both paths admit a two-colouring. The union contains the highlighted triangle. Letters denote the same sites throughout. The crossing of lines in the middle panel is not a site.

## 2. One exchange and a quantitative obstruction

On the path $a,b,c,d$, keep $bc$ and replace $ab,cd$ by $ac,bd$. The union contains the triangle $a,b,c$. By Theorem 1 the signed representation fails. Each individual four-site path can be two-coloured. The problem is keeping a single code across both.

**Linear readout.** For a complex unit row $c=u+iv$, its intensity on a real vector is a quadratic form with matrix $Q=uu^T+vv^T$ of rank at most two [5]. Single inputs and the equal pairs $(e_j+e_k)/\sqrt{2}$ recover all entries by polarization. That finite list suffices for linear responses. The continuity argument in Theorem 1 uses the full signed circles.

The least possible worst-case absolute intensity error of one real linear output on all real unit inputs is
$$
\ell(c)=\min_r\|Q-rr^T\|_{\mathrm{op}}=\frac{1-|\sum_j c_j^2|}{2}.
$$
Indeed, the two nonzero candidate eigenvalues are those of the two-column Gram matrix of $u,v$. Their sum is one and their difference is $|\sum_j c_j^2|$. Retaining the principal eigenvector achieves the smaller eigenvalue. Any rank-one approximation misses a direction in the top two-dimensional space. Zero eigenvalues are allowed.

**Proposition 2.** Run each of two graphs for time $h$, first the old graph and then the new one. Use positive couplings at least $g>0$ on the path edges in their respective pieces, with $ac,bd$ absent before and $ab,cd$ absent after. For the sum $E$ of the separate row losses of $UD$ at time $2h$, uniformly in the input mask,
$$
\liminf_{h\downarrow0}\ h^{-2}\inf_D E \ \ge\ 7g^2/2.
$$
This coefficient is sharp for isolated four-site paths with all active weights $g$. The worst input can differ by row. The sum is not the error for one common input.

**Proof.** Write $C=B_0+B_1$. Then $U=I+ihC+O(h^2)$. The product of the two eigenvalues of $Q$ is $\sum_{j<k}\operatorname{Im}(c_j\bar c_k)^2$ by the Gram determinant identity. The smaller eigenvalue differs from this product by its own square. Only pairs containing the row index contribute at second order. Thus
$$
E=2h^2\sum_{j<k} C_{jk}^2\cos^2(\theta_j-\theta_k)+O(h^3).
$$
The remainder is uniform since phase factors have unit modulus. Put $x=|\cos(\theta_b-\theta_c)|$. For each of $a,d$ the sum of the two squared cosines to $b,c$ is at least $1-x$ by the double-angle formula. Edge $bc$ has total weight at least $2g$. The sum divided by $g^2$ is at least $2-2x+4x^2\ge7/4$. Equality in the leading term holds at $x=1/4$ with symmetric middle phases and both outer axes perpendicular to their bisector. $\square$

## 3. The freely rewiring wave

The preceding result concerns replay. For the actual adaptive wave, each input may produce a different graph. Here an independent conservation law suffices.

Let $A$ be the adjacency matrix of a simple undirected graph of positive degrees $d_i$. Set $W_{ii}=\sqrt{3/d_i}$ and $B=WAW$. Our normalized model evolves by
$$
i\dot z=(3I-B)z,\qquad M=z^*z,\qquad H=3M-z^*Bz.
$$
The graph changes only at isolated transverse crossings of equality between the old and proposed energies. The field stays continuous. D+ also requires an increase of $\|(3I-B)z\|^2$. Both $H$ and $M$ are constant on every fixed piece and across accepted exchanges. The argument assumes finitely many events on compact time intervals, or a continuation preserving both quantities.

**Proposition 3.** If the field ever lies on two perpendicular axes assigned by a proper two-colouring, then $H=3M$ at the start. In particular, capture has probability zero for the 27P start distribution on any fixed finite graph in the ensemble.

**Proof.** Each term $2B_{ij}\operatorname{Re}(\bar z_i z_j)$ for an edge is zero on such a field. Therefore $3M-H=0$. In 27P the initial vector is a normalized complex Gaussian independent of the graph. Before normalization $z^*Bz$ is a nonzero real polynomial because the graph has an edge. Its zero set has Lebesgue measure zero. Normalization preserves its zeros. Conditioning on the graph completes the proof. $\square$

**A quantitative bound.** For any proper colouring split $z=r+u$ into its projection onto the chosen axes and the perpendicular remainder. Both pieces separately have zero quadratic form under $B$. As $\|B\|_{\mathrm{op}}\le3$ by normalized adjacency, the relative loss $f=\|u\|^2/M$ satisfies
$$
\delta=\frac{|3M-H|}{3M}\le2\sqrt{f(1-f)},\qquad
f\ge\frac{1-\sqrt{1-\delta^2}}2.
$$
Indeed $|z^*Bz|=2|\operatorname{Re}(r^*Bu)|\le 6\|r\|\|u\|$. The norm bound follows by summing $2|a_i a_j|\le |a_i|^2+|a_j|^2$ over edges with $a=Wz$. A fixed nonzero offset also excludes convergence to zero loss along properly coloured snapshots. The bound can shrink with graph size. It does not apply to a colouring with defective edges.

**A second barrier.** Suppose a current graph and a proposed replacement both respect the same axes and the wave is exactly in the sector. While the current graph persists, the sector persists up to common rotation. Both energies evaluated along it equal $3M$ throughout. A rule requiring a transverse crossing cannot trigger this replacement. Even changing the exchange geometry to preserve a common colouring would leave this trigger inactive on the exact sector.

## 4. Measuring what the old test omitted

For any sign assignment $s_j=\pm1$ give positive sites the real axis and negative sites the imaginary axis after a common phase rotation. Define the loss as the squared Euclidean residual divided by $M$. Minimizing over that rotation gives
$$
f_s(z)=\frac12\left(1-\frac{|\sum_j s_j z_j^2|}{M}\right).
$$
Indeed, the residual at angle $\alpha$ is $(M-\operatorname{Re}(e^{-2i\alpha}\sum_j s_j z_j^2))/2$ before division by $M$. On a prescribed bipartite history respecting these signs, $| \sum_j s_j z_j^2 |$ is constant because $SB+BS=0$ for $S=\operatorname{diag}(s)$. A perfect graph does not automatically repair the field.

For an optimistic lower bound $f_*$, minimize over all signs, disregarding the graph entirely. To maximize the length of the signed sum, project onto its own direction and choose each sign to maximize the projection. Sort the planar vectors $z_j^2$ modulo a half turn and sweep the sign flips. This costs $O(n\log n)$ and is the rank-two binary optimization underlying L1 principal components [6]. The signs and phase may change at every snapshot. This relaxation grants information a working local code would have to provide.

### Data from the earlier experiment

We reuse every normalized 27P main run. Each size has twelve starts with equal numbers of degree-two and degree-four sites. At time $t$ the original classifier takes $d=z(t)-z(t-0.5)$ and uses the sign of the real part of $d_j$ after rotation by minus half the argument of $\sum d_j^2$. This axis groups opposite motions. Opposite directions lie on the same line. The compact wave representation instead needs perpendicular lines.

| Sites | Edges crossing | Loss with those groups | Best free loss | Bipartite graphs |
|---:|---:|---:|---:|---:|
| 256 | 98.96% | 41.59% | 11.05% | 1 of 12 |
| 1024 | 98.89% | 46.14% | 14.40% | 0 of 12 |
| 2048 | 99.15% | 47.78% | 14.12% | 0 of 12 |
| All | 99.06% | 45.57% | 13.65% | 1 of 36 |

**Table 1.** Medians at 96.5, with counts in the last column. At 192.5 the pooled medians are 99.48%, 46.33% and 13.80%. Four graphs then admit a proper colouring. Across the 72 main readouts the smallest free loss is 8.11%. Even this optimistic error measures the field, not a particular screen. At time zero median free loss is 17.15%.

## 5. Checks, scope and prior work

With a numerical margin of $10^{-10}$ on the speed gain, the 36 replays give median assigned losses of 45.57% and 46.85%. Nine paired runs at half step give 46.92% and 47.07%. These are sensitivity checks, not independent samples. Across all three series the smallest absolute initial offset $|H-3M|$ is 0.004626 and maximum observed offset drift at the three sampled times is below $1.68\cdot10^{-8}$. The theorem uses exact conservation. The measured loss uses the sampled field directly.

**Positive control.** On a four-cycle with edge weight 1.5, two unit pulses at opposite vertices give intensity $\sin^2(3t)$ on an intermediate vertex. Reversing the sign of one pulse gives zero. This follows by reducing to the symmetric and antisymmetric pairs. The real code reproduces both outcomes. On a two-site edge the constant and alternating fields both have loss one half for a proper colouring. All edges still cross.

**Limits.** The real amplitudes here are signed and continuous with intensity equal to their square. The test allows a prescribed time parameter, graph storage, fixed source axes and common phase. A changing graph carries its own information. No minimal bit count follows. A code using a second time sample, a discontinuous reset, nonlocal decoding or coarse detectors faces a different problem. Theorem 1 does not transfer a prescribed history to nonlinear probes that change their own history. Proposition 3 concerns the actual field under the specified energy law. Neither determines the existence of other microscopic models.

### Selected comparisons

1. [Pemberton-Ross, Kay & Schirmer](https://arxiv.org/abs/1003.4290), Lemma 2. Real and imaginary sublattices for a bipartite controlled system supply the fixed-graph precedent.
2. [Biamonte & Turner](https://arxiv.org/abs/1703.02542). Gauge phases, bipartiteness and time symmetry. Equality of forward and backward probabilities is a different criterion.
3. [Herrman & Humble](https://arxiv.org/abs/1902.01346). A sequence of graph Hamiltonians supplies the prescribed-history setting.
4. [Herrman & Wong](https://arxiv.org/abs/2106.06015). Simplifications of dynamic walks highlight why one must specify the observation times.
5. [Evans & Lai](https://arxiv.org/abs/1709.08836), Lemma 3.4. The real part of a complex rank-one Gram matrix has rank at most two.
6. [Markopoulos, Karystinos & Pados](https://arxiv.org/abs/1405.6785), rank-two case. The free-sign optimization is an application of an existing technique.

**Replication.** See the [fixed protocol](sector-protocol.md), [data](../experiments/elastic/sector.csv), [snapshot check](../experiments/elastic/witness.py), [field audit](../experiments/elastic/sector.py) and [full run instructions](27-reproduce.md). The measured example and numerical tests are separate from the proofs. This draft was prepared with AI assistance and has not been independently peer reviewed.
