# Theory notes

Parts marked with ✍️ are still to be completed.

## 1. Distance on the sphere

A house with latitude $\varphi$ and longitude $\lambda$ is the unit vector

$$(\cos\varphi\cos\lambda,\ \cos\varphi\sin\lambda,\ \sin\varphi)$$

The dot product of two unit vectors is the cosine of the angle $\theta$ between them. Factoring out $\cos\varphi_1\cos\varphi_2$ and using the cosine subtraction formula:

$$d = R\arccos\big(\sin\varphi_1\sin\varphi_2 + \cos\varphi_1\cos\varphi_2\cos(\lambda_1-\lambda_2)\big)$$

- Longitudes only appear as a difference: rotating the Earth around its axis does not change distances.
- The cosine alone is not a distance: it is not proportional to the angle.
- For very close points the arccosine amplifies rounding errors: Rome-Rome gives about 13 cm instead of 0.

## 2. The exact shortest tour

**Brute force.** With $n \ge 2$ houses there are $n!$ orders. Since $d(a,b)=d(b,a)$, every tour is equivalent to its reverse, which leaves $n!/2$ distinct tours.

**Held-Karp.** To complete a trip we do not need the order in which the houses were visited, only which ones and where we are now. The state is therefore $(S, j)$, and $C(S,j)$ is the shortest path from the Pole that visits $S$ and ends at $j$:

$$C(\{j\}, j) = d(\text{Pole}, j), \qquad C(S, j) = \min_{i \in S\setminus\{j\}} \big[C(S\setminus\{j\}, i) + d(i,j)\big]$$

$$\text{optimum} = \min_{j \in V}\big[C(V, j) + d(j, \text{Pole})\big]$$

Time $O(2^n n^2)$, memory $O(2^n n)$. A second dictionary, `prev[S, j]`, remembers the chosen second-to-last stop, so the tour can be rebuilt backwards.

| $n$ | $n!/2$ | $2^n n^2$ |
|---|---|---|
| 10 | $1.8\cdot 10^6$ | $1.0\cdot 10^5$ |
| 20 | $1.2\cdot 10^{18}$ | $4.2\cdot 10^8$ |

## 3. Uniform houses on the sphere

Drawing the latitude uniformly in degrees crowds the houses near the poles: about a third of them end up beyond 60°, although those caps cover only 13.4% of the surface. The strip at latitude $\varphi$ has radius $\cos\varphi$, so the right density is

$$f(\varphi) = \tfrac12\cos\varphi, \qquad \varphi \in [-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$$

With inverse transform sampling, $U \sim \text{Unif}(0,1)$ gives $\varphi = \arcsin(2U-1)$.

✍️ Write out the step: integrate $f$, set $F(\varphi)=u$ and solve for $\varphi$.

## 4. The lazy sleigh

Rule: go to the nearest unvisited house. The number of distances checked is $n + (n-1) + \dots + 1 = n(n+1)/2 = O(n^2)$.

**Counterexample.** On a line, with the Pole at 0 and houses at −1.5, 1 and 4, the rule travels 13 km and the optimum is 11 (+18%). The house at 1 was on the way anyway, and going there first costs two extra passes over that stretch.

**Why 11 is optimal.** By the triangle inequality, every tour that visits $B$ and $C$ is at least $2\,d(B,C) = 11$ long.

Large mistakes usually happen at the end, when only a few houses are left, often far away.

## 5. The optimizing elf (2-opt)

A move reverses the piece of the tour from position $i$ to position $j$. Since the distance is symmetric, the inside of the piece keeps its length, so only two edges change:

$$\Delta = d(p_{i-1},p_j) + d(p_i,p_{j+1}) - d(p_{i-1},p_i) - d(p_j,p_{j+1})$$

Evaluating a move costs $O(1)$. When no move improves the tour we are in a **local minimum**, not necessarily the global one.

**Random restarts.** On the 10 cities, 1,000 random starts ended in minima of 51 different lengths, and 4 of them found the optimum. If $p$ is the success probability of one attempt, with $k$ independent attempts

$$P(\text{at least one success}) = 1-(1-p)^k \approx 1-e^{-pk}$$

With $p \approx 0.004$ (a rough estimate, based on 4 successes): about 33% for $k=100$ and 98% for $k=1000$.

## 6. Simulated annealing

To escape a local minimum, an uphill move $\Delta > 0$ is sometimes accepted, with probability $e^{-\Delta/T}$ (Metropolis). The temperature $T$ decreases during the run.

At fixed $T$ the algorithm is a Markov chain whose stationary distribution is the Boltzmann distribution:

$$\pi_T(x) \propto e^{-L(x)/T}$$

As $T \to 0$ the mass concentrates on the optimal tours.

✍️ Prove detailed balance, $\pi_T(x)P(x\to y) = \pi_T(y)P(y\to x)$, using the symmetry of the proposal.

**Choosing $T_0$.** A temperature that is too high immediately destroys a good starting tour, like a huge learning rate in fine-tuning. $T_0$ should be proportional to the small uphill moves (a low quantile of the positive $\Delta$), not to their mean, which is dominated by absurd moves. The number of steps must allow slow cooling. In finite time, the global optimum is not guaranteed.

## 7. The certificate

For the 200 houses the optimum is unknown. We need a number that no tour can go below.

**MST.** Removing one edge from the optimal tour leaves a path that connects all the houses, which is a spanning tree. Therefore

$$\text{MST} \le \text{optimum minus one edge} \le \text{optimum} \le \text{our tour}$$

and the true error is at most $(L - \text{MST})/\text{MST}$: replacing the optimum with a smaller number can only make the fraction larger.

**1-tree.** In a tour every house has two edges. Fix a house $c$: its two edges are at least as long as the two shortest ones leaving $c$, and the rest is a path through the other houses, at least as long as their MST:

$$\text{optimum} \ge \text{MST}(V\setminus\{c\}) + d_1(c) + d_2(c)$$

This holds for every $c$, so we keep the maximum.

| | MST | 1-tree | Best tour | Error at most |
|---|---|---|---|---|
| 10 cities | 48,967 | 59,397 | 65,326 (optimal) | 10.0% |
| 200 houses | 202,392 | 205,263 | 242,236 | 18.0% |

On the 10 cities the bound says 10% even though the tour is optimal: the certificate is true, but not tight.

## 8. One million houses

**The serpentine.** Cut the globe into latitude strips of height $h$ and sweep them in a zigzag, sorting the houses by longitude: $O(n \log n)$.

The total horizontal distance is about $A/h$, with $A = 4\pi R^2$. Vertically, each of the $n$ hops costs on average $\mathbb{E}|X-Y| = h/3$, with $X, Y$ uniform in $[0,h]$. So

$$L(h) \approx \frac{A}{h} + \frac{nh}{3}, \qquad L'(h) = 0 \Rightarrow h^* = \sqrt{\frac{3A}{n}}, \qquad k = \frac{\pi R}{h^*} = \sqrt{\frac{\pi n}{12}}$$

At the optimum the two terms are equal and $L(h^*) = \frac{2}{\sqrt3}\sqrt{nA} \approx 1.155\sqrt{nA}$. This is an overestimate, because $x+y \ge \sqrt{x^2+y^2}$: the sleigh flies diagonally. With one million houses we measure about $0.922\sqrt{nA}$.

**Elf with a window.** Houses that are close in the serpentine are usually close on the globe. By trying only pieces of length at most $w$, one pass costs $O(nw)$ instead of $O(n^2)$.

**How long is the optimum?** Beardwood-Halton-Hammersley theorem (1959): for uniform random houses

$$\frac{L_{\text{opt}}}{\sqrt{nA}} \to \beta \approx 0.7124 \quad \text{almost surely}$$

where $\beta$ is a numerical estimate. This is an asymptotic estimate for random houses, not a certificate: the 1-tree bound, instead, holds for any instance.

## 9. Arriving at night

Santa must arrive between 11 pm and 6 am, local solar time. Since local time = UTC + $\lambda/15$, and counting hours past midnight without resetting them, the window of house $j$ in UTC is

$$[a_j, b_j] = \Big[23 - \frac{\lambda_j}{15},\ 30 - \frac{\lambda_j}{15}\Big]$$

Windows open first in the east, so in general it pays to fly west. From $\lambda = 180$ to $\lambda = -180$ the night covers $7 + 24 = 31$ hours in total.

**Held-Karp with a clock.** The state is still $(S, j)$, but $C(S,j)$ becomes the earliest time we can be at $j$ after visiting $S$. At speed $v$:

$$t = \max\Big(a_j,\ \min_{i \in S\setminus\{j\}}\Big[C(S\setminus\{j\}, i) + \frac{d(i,j)}{v}\Big]\Big), \qquad C(S,j) = \begin{cases} t & \text{if } t \le b_j \\ +\infty & \text{otherwise}\end{cases}$$

Keeping only the earliest arrival is safe, because whoever arrives first can wait and then copy whoever arrives later.

**Minimum speed.** If $v$ is enough, so is any higher speed (the sleigh can slow down). Feasibility is therefore monotone and we can use bisection: about $\log_2(1000) \approx 10$ trials to go from a 1,000 km/h interval to a 1 km/h one.

**Possible extensions:** sleigh capacity, time spent at each house, fixed departure time.
