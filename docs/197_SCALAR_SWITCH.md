# 197 — Fixed scalar syntax for all stiffnesses and all placement labels

[Strict witness](196_SCALAR_CONTACT.md) · [Boundaries](188_TRANSITION_SETS.md) · [Finite algebraic limitation](194_ALGEBRAIC_OBSTRUCTION.md)

The following is a formula generator for a prescribed maximum n. An index bound that depends on a quantified scalar is **not** an instruction to print that many variables. The decoding and summation rules below expand to fixed first-order predicates. They give exact mathematical truth conditions, not a numerical shortcut.

## 1. Scalar primitives

We use the distinction in real definability theory between algebraic descriptions and expansions that can define integers (compare [Hieronymi, Defining the set of integers in expansions of the real field by a closed discrete set](https://arxiv.org/abs/0906.4972)). The concrete encoding needed here is proved directly. The only nonalgebraic primitives needed are unrestricted sine and exponential, with fixed constants $\pi,\log 2$. Equivalently the sine test can use the zeros of the entire reciprocal gamma function $1/\Gamma(-x)$ on $x\ge0$, by [the reciprocal gamma zeros](https://dlmf.nist.gov/5.2#i) at the nonpositive integers. No claim that a named function evaluates the obstacle is involved.

Define
$$
N(j):=(j\ge0)\land(\sin(\pi j)=0),\qquad
F(x,m):=N(m)\land m\le x<m+1\quad(x\ge0).
$$
Write $[x]$ for the unique m in F. Let $b(z)=\tfrac12(1+z/(1+|z|))$ be a bijection from the real line onto $(0,1)$. For $0\le u<1$ and $N(j)$ set
$$
D(u,j)=[2^{j+1}u]-2[2^ju],\qquad 2^v=\exp(v\log 2).
$$
This defines the binary digit indexed from zero with the terminating convention at dyadic numbers.

For an array of length m, $N(m)$ and $m>0$, a **single real** $0\le c<1$ stores any real entries. The read predicate is
$$
\mathsf{Read}(c,m,i,z):=
N(i)\land i<m\land
\forall j\ [N(j)\Rightarrow D(c,mj+i)=D(b(z),j)].
$$
Every real m-tuple has such a code by interleaving the canonical binary expansions. No component has an eventually all-ones tail, hence the interleaving is canonical. Conversely every successful read is unique because binary digits determine a real number in $[0,1)$. Require successful reads at every valid index of every input array; do not assume arbitrary codes are valid. An empty array needs no reads. Multi-indices are flattened by row-major arithmetic, for example $i(d+1)+j$. These statements use infinitely precise real variables, not floating-point encodings.

## 2. Finite expansion rules

An indexed sum $s=\sum_{i=0}^{m-1} f(i)$ is shorthand for the following fixed predicate with a fresh code c:
$$
\begin{aligned}
\exists c\in[0,1):\ &\mathsf{Read}(c,m+1,0,0)\land\mathsf{Read}(c,m+1,m,s)\\
&{}\land\forall i\ \big[(N(i)\land i<m)\Rightarrow
\exists u,v,w\ \big(
\mathsf{Read}(c,m+1,i,u)\land
\mathsf{Read}(c,m+1,i+1,v)\\
&\hspace{42mm}\land\mathsf{Value}_f(i,w)\land v=u+w\big)\big].
\end{aligned}
$$
Require $N(m)$. Replace the initial value by one and $v=u+w$ by $v=uw$ for a product. Induction on the actual finite m proves both directions, including empty sums and products. Powers of a real to nonnegative integer exponents are products, with $0^0=1$ in monomials. Binomial coefficients use factorial products and nonzero denominators. Thus these rules involve no recursion on formulas of input-dependent depth. Expand the fixed expression tree of Stage 196, inserting each inner predicate at the next outer level. Derivative, convolution, basis conversion, point and patch observations and the energy have fixed nesting depths. The k hard normal factors can equally be multiplied by k ordinary convolution steps since $k\le n$ is fixed for each disjunct.

Define $\mathsf B(P,z)$ by existentially choosing d with $N(d)$ and six valid codes of length $(d+1)^2$, imposing nonnegative Q coefficients by a universal index test and then applying Stage 196 Section 2 and its final scalar comparisons. This spells out a fixed finite real formula for (196.1). It has no function-valued variables, quantified fields, integrations, extrema over modes or limit operations. It uses unbounded quantifiers over integers through N, including the digit equality in Read.

## 3. Winner and boundary without an eigenvalue or a contact operator

For two compact competing classes C and D at the query parameter $\theta$ define
$$
\boxed{\mathsf W(C,D;\theta):=
\exists P\in C\ \exists z>0\
[\neg\mathsf B(P,z)\land\forall Q\in D\ \mathsf B(Q,z)].} \tag{197.1}
$$
Use the box and squared pitch constraints of Stage 193 for every layout variable. Finite unions of counts mean finite disjunctions for existential layout tests and conjunctions for universal ones. For identical bolts test unlabelled windows by the union of their finitely many permutations. If C is empty the statement fails. If D is empty and C is nonempty it holds by positive free stress.

Equation (196.1) gives $\lambda(P)\ge z$ and every D stress strictly below z. Compactness and attainment on D make its maximum strictly smaller. Conversely choose a winning C layout and its value as z. This proves strict comparison including equality cases without prespecifying a critical mode. The condition for P to be optimal is
$$
\mathsf O(P;\theta):=(P\in X)\land\neg\mathsf W(X,\{P\};\theta),
$$
where X is the full feasible family at the requested count or all counts through n. This uses no lexicographic perturbation.

For a strict region predicate A on an admissible slice S define the single scalar-quantifier block
$$
\mathsf{Near}(A,\theta):=
\neg\exists r>0\ \forall y\in S\
[\,|y-\theta|^2<r^2\ \Rightarrow\ \neg A(y)\,].
$$
Use compactified stiffness coordinates $q=w/(1+w)$ and split $q=1$ into hard rows before evaluating $\mathsf B$. Thus even hard endpoints can be approached from finite stiffness. For each label C let $A_C$ be victory over the union of the other alternatives. For separated open windows use $\mathsf W(X,X\setminus C;\theta)$ so the competitor is compact. The direct switch condition is
$$
\boxed{\theta\in S\land\mathsf{Near}(A_C,\theta)\land\mathsf{Near}(A_D,\theta).} \tag{197.2}
$$
It requires nearby strict winners of both kinds. A tie-only band is distinct. For a prescribed list of active setback and pitch inequalities set A to existence of P satisfying $\mathsf O$ with exactly those equalities and strict remaining slacks. Insert A and its negation into (197.2) for the active-pattern boundary. Feasibility itself uses only the original polynomial rules. The same formulas cover continuous motion through a prescribed coordinate cut.

## 4. Scope

For each n these rules expand to a finite string using arithmetic, comparisons, sine, exponential and a finite number of real quantifiers. There is no projection oracle in that string. The logical price is material: exact real codes, arbitrary integer tests, and neighborhood quantification. In particular writing Near does not give a finite sampling radius. No decision procedure, finite bound on trial degree or finite number of special-function evaluations at the supplied parameters follows. Stage 194 excludes purely semialgebraic rules. The unrestricted integer predicate here lies outside that class. The construction neither proves nor assumes impossibility for all larger function classes.
