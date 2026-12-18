# 235 — Bounding the tilt relative to the negative core

[Evaluation norm](233_LOG_RESONANCE.md) · [Directional repair](234_TILT_DIRECTION.md)

Use the assumptions and negative sequence of Stage 233. Write
$$
 v=\frac{u}{2k},\quad l=C/v,\quad R=e^{-l},\quad
 m=\frac{T^T(H_x-kI)T}{t^2},\quad B_0=1+l m .
$$
Here $e^{-l}$ denotes the exponential. The preceding stages give $l\sim L$ and $B_0=o(l)$. There are constants independent of the sequence index such that eventually
$$
 \boxed{w\le v+O(v^2),\qquad
 \frac{c}{\sqrt{1+\log B_0}}\le\frac{t}{R}\le K B_0.} \tag{235.1}
$$
In particular, if the signed quadratic part is isotropic or $m=O(1/l)$, the two scales are comparable and $w=v+O(v^2)$. No relation between the plate axes and tilt is used.

## 1. An upper price independent of direction

Over the compact source ball of Stage 233 use the fibers with prescribed positive $(v,t)$ and $e\le0$. Take the supremum of $P/(1+P)$ with $P=[w-v]_+/v^2$, using zero on empty fibers. As in Stage 234 Section 2, the value at any $t=o(v^N)$ for all N differs from its one-sided limit at fixed v by at most v for sufficiently small v. If P were unbounded on the original sequence, pass to a subsequence tending to infinity in P. The supremum would tend to one also at $t=R$ for the same v.

But on every such fiber at $t=R$ use the radial correction of Stage 234, discarding any extra directional curvature. Subtract the entire tilt with the same inner radius $K_1t$ in both directions. The residual is bounded by a constant times $r^2/(K_1 l)$ and fits the corrected margin for large fixed $K_1$. The radial and tilt corrections are orthogonal in bending. The radial cost is $O(R^2/l^2)$ and the tilt cost is $Ct^2/l+O(t^2/l^2)$ including lower orders. Hard nonnegativity gives $w\le C/l+O(l^{-2})$ uniformly there. Hence P stays bounded, a contradiction.

## 2. The upper scale

Put $\Delta=\log(t/R)=l-L=o(l)$, $d_+=\max(\Delta,0)$ and $s=t/(B_0+d_+)$. Translate the pin to zero. Opposite the tilt, at $z=-sT/t$, the signed gap is
$$
 -ts+s^2\left(m+\frac{k}{l}\log(s/R)+O(s^\alpha)\right).
$$
Since $\log(s/R)\le d_+$, its deficit is at least $d_0=ts(1-K_2/l)$ for a fixed constant. By (233.2) the ratio $d_0/\|\ell_z\|_*^2=O((B_0+d_+)/l)=o(1)$. Hence Stage 233 Section 2 gives
$$
 w\ge\frac{C(1-K_2/l)^2}{L+\log(B_0+d_+)+O(1)} .
$$
The upper price implies $\Delta\le\log(B_0+d_+)+O(1)$. For positive $\Delta$ use $B_0+\Delta\le B_0(1+\Delta)$ first to get $\Delta=O(1+\log B_0)$, then substitute back to get $\Delta\le\log B_0+O(1)$.

## 3. The lower scale requires a second measurement

Suppose $D=-\Delta\ge0$, so $s=t/B_0$. For the loaded correction h of Stage 233 write $a=a(h)$, $N=\|\ell_z\|_*^2$, and let p be the A-Riesz representative of $\ell_z$. Set $\bar h=d_0 p/N$. Then
$$
 A[h-\bar h]+2(f-b_x-d_0/N)a
 \le w t^2-d_0^2/N
 \le K_3 t^2(1+D+\log B_0)/l^2 .
$$
The first inequality follows by expanding the square and using $\ell_z h\ge d_0-a$. The second follows from Sections 1–2 with $L=l+D$. The coefficient of a is bounded below by f eventually.

Let $\nu$ be a minimum eigenvector of unit length, $r=R/2$, and
$$
 E_r h=\tfrac12(g_h(r\nu)+g_h(-r\nu))-g_h(0).
$$
We have $\|E_r\|_*=O(r)$ by subtracting an affine polynomial on a scaled disk and using the $H^2$ point embedding there. Also $|E_r p|\le K_4 rs$. Indeed the difference between p and the cutoff lift in Stage 233 has A-norm $O(s)$. For the lift scale the kernel by r. The term proportional to $\log r$ in the difference of squared distances is affine and disappears. On the scaled disk the remaining kernel $|y|^2\log|y|$ has bounded first derivative, and $s/r\le2$, giving $O(r^2 s/r)$. Thus $|E_r\bar h|=O(rt/l)$.

Averaging feasibility at the two points cancels the signed tilt, leaving $a+E_r h\ge c_1 r^2/l$ because the signed quadratic coefficient is $-k\log 2/l+O(r^\alpha)$. Consequently with $J=1+D+\log B_0$,
$$
 c_1 r^2/l\le K_5(t^2 J/l^2+rt\sqrt J/l).
$$
It follows that $e^D=2r/t\le K_6\sqrt{1+D+\log B_0}$. Squaring and absorbing the linear D by the exponential gives (235.1). For bounded $B_0$, Section 2 now supplies the matching lower price.

## 4. Implication for the inverse problem

A source family violating any necessary bound above cannot generate a positive local crossing limsup at zero reaction. For example a uniform power separation $t\ge c v^q$ on the relevant negative-energy sources excludes it immediately. Within the window the two estimates can agree to leading order. They do not determine the sign of the next difference between the loaded cost and the available energy. No actual plate realizing such excess has been constructed here.
