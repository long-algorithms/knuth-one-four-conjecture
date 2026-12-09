# Factorial-window collisions for ordinary arguments

Recovered from the October 09, 2026 discussion “Knuth Conjecture Results”. The almost-everywhere result does not establish the selection step on the reachable sequence.

## 1. The arithmetic statement we need

For a large integer $A$, put
$$
L=\lfloor\log_2 A\rfloor,\qquad
q=\lfloor\log_2 L\rfloor,\qquad
H=2^q,
$$
and
$$
d=\lceil\log_2(128L)\rceil.
$$

We examine the $q$-bit windows
$$
b_j(A)=
\left\lfloor\frac{A}{2^{j-q}}\right\rfloor\bmod H,
\qquad
2q+3\le j\le L-d.
$$
Their number is
$$
M=L-d-2q-2=L-O(\log L).
$$

Write
$$
N_b(A)=\#\{j:b_j(A)=b\},
$$
and define
$$
E(A)=\sum_{b=0}^{H-1}N_b(A)^2,\qquad
D(A)=\#\{b:N_b(A)>0\}.
$$
Thus $E$ counts ordered pairs of coincident windows, including the diagonal.

The sufficient arithmetic target we isolated concerns
$$
A_n=\left\lfloor\log_2((n!)!)\right\rfloor.
$$
It would suffice to prove
$$
\boxed{E(A_n)\le L_n^{1+o(1)}}
\tag{1}
$$
along an unbounded sequence of reachable $n$. By Cauchy–Schwarz,
$$
D(A_n)\ge \frac{M_n^2}{E(A_n)},
$$
so (1) implies
$$
D(A_n)\ge L_n^{1-o(1)}.
\tag{2}
$$
Our missing-word argument then rules out a missing integer.

The distinction between **arbitrary factorial arguments** and **reachable factorial arguments** is essential in everything below.

## 2. A quantitative almost-everywhere collision theorem

The following arithmetic statement does have an elementary proof.

### Theorem 1

For an ordinary integer $m$, set
$$
a(m)=\lfloor\log_2(m!)\rfloor,
$$
and choose $L_m,q_m,M_m$ and the windows from $a(m)$ as above.

There is an absolute constant $c>0$ such that, for all sufficiently large $X$, every $m\in[X,2X)$, apart from at most
$$
\boxed{
X\exp\!\left[-c\,\ln\ln X\,\ln\ln\ln X\right],
}
\tag{3}
$$
satisfies
$$
\boxed{
E(a(m))\le M_mq_m^2.
}
\tag{4}
$$
In particular,
$$
D(a(m))
\ge \frac{M_m}{q_m^2}
=L_m^{1-o(1)}.
\tag{5}
$$

This theorem makes no assumption that factorial digits behave randomly.

### Proof: first count bad binary strings

Choose an integer $A$ uniformly from
$$
[2^L,2^{L+1}).
$$
Its lower $L$ bits are independent fair bits. All our windows lie within those lower bits.

The windows overlap, so we cannot regard all their values as independent. Instead, partition their endpoints $j$ by their residue modulo $q$.

Within any one residue class, the windows use disjoint sets of $q$ bits. Therefore, for a fixed word $b$ and residue class $\alpha$, its count has distribution
$$
N_{\alpha,b}\sim\operatorname{Bin}(n_\alpha,H^{-1}),
$$
where
$$
n_\alpha\le \left\lceil\frac Lq\right\rceil.
$$
Since $H>L/2$, for sufficiently large $L$,
$$
\frac{n_\alpha}{H}\le\frac4q.
$$

For any positive integer $t$, the elementary binomial tail bound gives
$$
\begin{aligned}
\Pr(N_{\alpha,b}\ge t)
&\le \binom{n_\alpha}{t}H^{-t}\\
&\le \left(\frac{e n_\alpha}{tH}\right)^t\\
&\le \left(\frac{4e}{qt}\right)^t.
\end{aligned}
$$

If the total number of occurrences of $b$ is at least $qt$, some residue class contributes at least $t$. Taking a union bound over all $qH$ pairs $(\alpha,b)$, we obtain
$$
\boxed{
\Pr\!\left(\max_bN_b(A)\ge qt\right)
\le Hq\left(\frac{4e}{qt}\right)^t.
}
\tag{6}
$$

This is the collision estimate with overlaps accounted for.

Choose $t=q$. Then
$$
\Pr\!\left(\max_bN_b(A)\ge q^2\right)
\le Hq\left(\frac{4e}{q^2}\right)^q
=\exp[-(2+o(1))q\ln q].
\tag{7}
$$
Outside this exceptional set,
$$
E(A)
=\sum_bN_b(A)^2
\le \left(\max_bN_b(A)\right)\sum_bN_b(A)
\le Mq^2.
\tag{8}
$$

### Transfer this count to factorial logarithms

The map
$$
m\longmapsto a(m)=\lfloor\log_2(m!)\rfloor
$$
is injective for $m\ge2$: before taking floors, consecutive values differ by
$$
\log_2(m+1)>1.
$$

Moreover, for $m\in[X,2X)$,
$$
a(m)\asymp X\log X.
$$
Thus these values lie in a bounded number of consecutive binary-length classes, containing altogether $O(X\log X)$ ambient integers.

Their parameters satisfy
$$
L_m=\log_2 X+\log_2\log_2 X+O(1),
$$
and hence
$$
q_m=\frac{\ln\ln X}{\ln2}+O(1).
$$

Because the map is injective, the number of bad factorial arguments is at most the number of bad ambient integers. By (7), this is at most
$$
O(X\log X)\exp[-(2+o(1))q_m\ln q_m].
$$
The factor $\log X$ is absorbed into the exponential decay, giving (3). Equations (4) and (5) follow. $\square$

The random bits in this proof are simply a device for **counting exceptional integers**. No randomness is attributed to the actual factorial sequence.

## 3. An exact obstruction: infinitely many factorials have only one central window

The almost-everywhere qualification cannot be removed.

### Theorem 2

There are infinitely many ordinary factorials $Q=m!$ whose associated integer
$$
A=\lfloor\log_2 Q\rfloor
$$
satisfies
$$
\boxed{D(A)=1,\qquad E(A)=M^2.}
\tag{9}
$$

### Proof

For each sufficiently large integer $h$, let
$$
m_h=\min\{m:\log_2(m!)\ge 2^h\}.
$$
By minimality,
$$
2^h
\le \log_2(m_h!)
<2^h+\log_2m_h.
\tag{10}
$$

For $h\ge3$, we have $m_h\le2^h$. Indeed, the last $2^{h-1}$ factors in $(2^h)!$ each contribute at least $h-1$ to its binary logarithm, so
$$
\log_2((2^h)!)
\ge 2^{h-1}(h-1)
\ge 2^h.
$$
Consequently, (10) gives
$$
2^h\le\log_2(m_h!)<2^h+h.
$$
Therefore
$$
A_h:=\lfloor\log_2(m_h!)\rfloor
=2^h+t_h,
\qquad 0\le t_h<h.
\tag{11}
$$

Here $L=h$ and $q=\lfloor\log_2h\rfloor$. All nonzero bits of $t_h$ lie at positions at most $q$. The leading bit $2^h$ lies at position $h$.

But every retained window lies strictly between these two regions: its lowest possible bit position is $q+3$, and its highest possible position is below $h$. Every retained window is therefore
$$
00\cdots0.
$$
This proves (9). $\square$

These are exact examples within the ordinary factorial family. They show why smoothness of $\log\Gamma$, Stirling’s formula, or factorial growth alone cannot establish a uniform collision bound.

They leave our existential target open: we have not shown that the selected $m_h$ are factorial arguments $n!$, nor that all good reachable arguments are excluded.

## 4. A stronger consequence of a missing integer

There is a separate structural improvement that I think is worth retaining.

Let
$$
F(n)=n!,\qquad R(n)=\lfloor\sqrt n\rfloor,
$$
and let $S\subseteq\mathbb N_{>0}$ be closed under both operations. Write
$$
S(X)=\#(S\cap[1,X]).
$$

### Theorem 3

If some $m\ge2$ is absent from $S$, define
$$
\delta_m
=\log_2\!\left(\frac{\ln(m+1)}{\ln m}\right)>0.
$$
Then
$$
\boxed{
S(X)\ll_m X^{\,1-\delta_m/(96\ln2)}.
}
\tag{12}
$$

In particular, for the reachable set $K$,
$$
\boxed{
\limsup_{X\to\infty}\frac{\ln K(X)}{\ln X}=1
\quad\Longleftrightarrow\quad
K=\mathbb N_{>0}.
}
\tag{13}
$$

Thus a lower bound
$$
K(X_j)\ge X_j^{1-o(1)}
$$
along **any unbounded sequence of scales** would suffice. We do not need such a bound at every scale.

### Step 1: a missing integer gives a forbidden phase interval

Set
$$
I_m=
[\log_2\log_2m,\ \log_2\log_2(m+1))
\pmod1.
$$
This is an arc of length $\delta_m$.

For sufficiently large $P$, membership
$$
\{\log_2\log_2P\}\in I_m
$$
means that for some nonnegative integer $k$,
$$
m\le P^{1/2^k}<m+1.
$$
Since
$$
R^k(P)=\lfloor P^{1/2^k}\rfloor,
$$
it follows that $R^k(P)=m$.

Therefore, when $m\notin S$, every sufficiently large $P\in S$ has phase outside $I_m$.

### Step 2: apply the phase restriction to a long root chain

Take $n\in S$ and set
$$
Q=n!,\qquad
B=\log_2Q,\qquad
A=\lfloor B\rfloor,\qquad
L=\lfloor\log_2B\rfloor.
$$
For each $i$, define
$$
u_i=R^iQ=\left\lfloor2^{B/2^i}\right\rfloor,
\qquad
P_i=u_i!.
$$
Both $u_i$ and $P_i$ belong to $S$.

We need an elementary approximation with an explicit error:
$$
\left|
\log_2\log_2\bigl(\lfloor2^s\rfloor!\bigr)
-\bigl(s+\log_2s\bigr)
\right|
\le\frac8s
\qquad(s\ge4).
\tag{14}
$$

For completeness, let $k=\lfloor2^s\rfloor$, $t=\log_2k$, and $c=\log_2e$. The factorial bounds
$$
(k/e)^k\le k!\le k^k
$$
give
$$
t+\log_2(t-c)
\le \log_2\log_2(k!)
\le t+\log_2t.
$$
Also $0\le s-t\le1/s$ for $s\ge4$. Comparing these two bounds with $s+\log_2s$ gives (14).

Now put
$$
r=\left\lceil\log_2\frac8{\delta_m}\right\rceil,
\qquad
b_0=r+4.
$$
Use the indices
$$
r+1\le i\le L-b_0.
$$
For them,
$$
s_i:=\frac B{2^i}\ge2^{b_0}.
$$
Applying (14) and replacing $B$ by $A$ in the first term gives
$$
\log_2\log_2P_i
=\frac A{2^i}+\log_2B-i+e_i,
$$
with
$$
\begin{aligned}
|e_i|
&\le 8\,2^{-b_0}+2^{-(r+1)}\\
&=2^{-r}\\
&\le\frac{\delta_m}{8}.
\end{aligned}
\tag{15}
$$

These $P_i$ are sufficiently large for the forbidden-phase argument. Indeed,
$$
s_i\ge2^{b_0}\ge\frac{128}{\delta_m},
$$
while
$$
\delta_m\le\frac1{m\ln m\ln2}.
$$
Thus even the smallest $u_i$ in this range is far larger than $m$.

### Step 3: one fixed-length word is absent from almost all the bits of $A$

Translate the forbidden arc $I_m$ by $-\log_2B$.

Its middle half contains a dyadic interval of length $2^{-r}$, with closure inside that middle half. Let $w=w(n)$ be the corresponding binary word of length $r$.

By (15), an ideal phase
$$
\left\{\frac A{2^i}\right\}
$$
inside that interval would force the actual phase of $P_i$ into $I_m$. Hence none of these ideal phases lies in the interval.

The first $r$ binary digits of
$$
\left\{\frac A{2^i}\right\}
$$
are precisely the bits of $A$ at positions
$$
i-1,i-2,\ldots,i-r.
$$
As $i$ ranges from $r+1$ to $L-b_0$, these are **all** the length-$r$ subwords of the core consisting of bit positions
$$
L-b_0-1,L-b_0-2,\ldots,1.
$$
That core has length
$$
T=L-b_0-1.
$$

We have proved:

> For every sufficiently large $n\in S$, the binary representation of $\lfloor\log_2(n!)\rfloor$, after removing only $O_m(1)$ boundary bits, avoids some word of length $r$.

The word may depend on $n$. There are only $2^r$ possible choices, and $r$ depends only on the missing integer $m$.

The fixed number of discarded bits is what makes this argument stronger than the earlier microscopic-window estimate.

### Step 4: count words avoiding a specified word

Fix any binary word $w$ of length $r$. In a uniformly random block of $2r-1$ bits, let $Z$ count its occurrences at the $r$ possible starting positions.

Then
$$
\mathbb EZ=r2^{-r}=:\mu.
$$
Two occurrences at offset $d<r$ have joint probability either zero or $2^{-r-d}$, depending on whether their overlapping bits are compatible. Therefore
$$
\begin{aligned}
\mathbb EZ^2
&\le \mu+
2\sum_{d=1}^{r-1}(r-d)2^{-r-d}\\
&\le3\mu.
\end{aligned}
$$
The second-moment inequality yields
$$
\Pr(Z>0)
\ge\frac{(\mathbb EZ)^2}{\mathbb EZ^2}
\ge\frac{r}{3\cdot2^r}.
\tag{16}
$$

Partition a $T$-bit string into disjoint blocks of length $2r-1$. If the whole string avoids $w$, each complete block does. By independence, the number of such strings is at most
$$
2^T
\left(1-\frac{r}{3\cdot2^r}\right)^{\lfloor T/(2r-1)\rfloor}.
$$
Define
$$
\eta_r=
-\frac{\log_2\!\left(1-\frac{r}{3\cdot2^r}\right)}
{2r-1}.
$$
The avoidance count is consequently
$$
\ll_r 2^{(1-\eta_r)T}.
\tag{17}
$$

Allowing the finitely many boundary bits and the $2^r$ possible forbidden words, the number of possible $A$ of binary length $L+1$ is
$$
\ll_m 2^{(1-\eta_r)L}.
\tag{18}
$$

### Step 5: return to the original integers

Again,
$$
n\longmapsto\lfloor\log_2(n!)\rfloor
$$
is injective for $n\ge2$. For $n\le X$,
$$
\lfloor\log_2(n!)\rfloor\le X\log_2X.
$$
Summing (18) over the possible binary lengths gives
$$
\boxed{
S(X)\ll_m (X\ln X)^{1-\eta_r}.
}
\tag{19}
$$

Finally,
$$
\eta_r
>
\frac{2^{-r}}{6\ln2}
>
\frac{\delta_m}{96\ln2}.
$$
The first inequality follows from $-\ln(1-z)>z$; the second follows from the definition of $r$, which gives $2^{-r}>\delta_m/16$.

The strict difference between these exponents absorbs the logarithmic factor in (19), proving (12). Equation (13) follows immediately. $\square$

## 5. Why these proofs still do not establish the requested statement

Theorem 1 controls
$$
\lfloor\log_2(m!)\rfloor
$$
for almost every ordinary integer $m$.

Our chosen arithmetic family samples it at
$$
m=n!,
$$
with the further condition that $n$ is reachable. Below $X$, there are only
$$
O\!\left(\frac{\log X}{\log\log X}\right)
$$
factorial arguments $m=n!$. The exceptional set allowed by (3) is vastly larger. It could contain **every one of those arguments**.

That is a precise quantifier obstruction:
$$
\text{almost every ordinary }m\text{ is good}
$$
does not imply
$$
\text{some arbitrarily large reachable factorial argument is good}.
$$

The new counting theorem gives another sufficient route:
$$
\limsup_{X\to\infty}\frac{\ln K(X)}{\ln X}=1.
$$
But I have not proved that lower bound either. Our collision estimate over a full interval of source integers cannot supply it without a lower bound on the path mass contributed by the reachable sources. Restricting an upper energy bound to a sparse source set preserves the upper bound; it does not preserve the required mass.

### Stirling’s approximation is already accurate enough

It is also possible to isolate the remaining arithmetic more sharply. Let
$$
N=n!,\qquad u=\log_2N,
$$
and define
$$
C_n=\left\lfloor N(u-\log_2e)\right\rfloor.
$$
Stirling’s bounds imply, for sufficiently large $n$,
$$
0\le A_n-C_n\le L_n.
\tag{20}
$$

Every retained window has divisor
$$
2^{j-q}\ge 8H>4L_n.
$$
Thus replacing $C_n$ by $A_n$ changes each window label by either zero or one, cyclically modulo $H$.

With the window parameters and index range kept fixed from $A_n$, the two collision energies differ by at most a factor of two. To see this, split the occurrences in each bin into those that stay and those that advance, and apply
$$
(x+y)^2\le2x^2+2y^2
$$
in both directions.

So the unresolved issue can already be expressed as the central binary complexity of
$$
\boxed{
\left\lfloor n!\log_2(n!/e)\right\rfloor.
}
\tag{21}
$$
The approximation and floor errors are controlled. The required digit-complexity lower bound is still missing.

The recent Bugeaud preprint we checked supplies digit-complexity restrictions for integers with fixed prime support, including powers of $3$. We have no corresponding fixed-prime-support structure for (21), and that theorem does not furnish the window estimate needed here.

**The arithmetic statement remains unproved in this work.** What is now established is a quantified density-one collision theorem, an exact family of maximally colliding factorial examples, and the stronger implication that any missing integer forces $K(X)\ll X^{1-\eta}$ for some fixed $\eta>0$. Selecting a good reachable factorial argument—or proving upper counting exponent one for $K$—is still the step needed to close the conjecture.
