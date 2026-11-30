# Rubiks-Cube-SAT-Solver

Decides whether a given 2x2 Rubik's cube can be solved in at most $k$ moves, by reducing the question to SAT. The script encodes the instance into DIMACS CNF, solves it with glucose and the decodes the result into a sequence of moves

## problem desription

A 2x2 cube has 24 stickers. We number the sticker positions face by face (U = up, R = right,
F = front, D = down, L = left, B = back):
 
```
              | 0  1|
              | 2  3|                  U
        |16 17| 8  9| 4  5|20 21|    L F R B
        |18 19|10 11| 6  7|22 23|      D
              |12 13|
              |14 15|
```

Positions: $P = \{0, \dots, 23\}$. Colours: $C = \{U, R, F, D, L, B\}$. Each colour is named after
the face it belongs to in the solved cube.
----------------------------------------------------
A state is a function $s : P \to C$. The solved state is `UUUURRRRFFFFDDDDLLLLBBBB`.

A 2x2 has no fixed centres, so we keep the down back left corner (positions 14, 18, 23) ins place
and only turn the faces U, R and F. Nothing is lost: turning D is the same as turning U and
rotating the whole cube. This also makes the solved state unique.

Moves: $M = \{U, U', U2, R, R', R2, F, F', F2\}$. $X$ is a clockwise quarter turn, $X'$ an
anticlockwise quarter turn and $X2$ a half turn. Each move $j$ is a permutation $\pi_j$ of $P$.
Applying $j$ to $s$ gives $s'(p) = s(\pi_j(p))$.

----------------------------------------------------
***parameter*** a start state $k \ge 0$.

***question:*** is there a sequence of $\ell \le k$ moves $j_1, \dots, j_\ell \in M$ that turns $s_0$
into $s^*$? basically is there a sequence of moves of length k that solve the scambeled cube state. If yes,output it.

----------------------------------------------------

## Encoding
We add a dummy move "none" ($\pi_{none}$ = identity), so that exactly $k$ steps are always used,
but solutions with fewer real moves are still possible. $M' = M \cup \{none\}$ has 10 options.
 
**Variables**
1) $x(t, p, c)$: after $t$ moves, position $p$ has colour $c$, for $t = 0..k$. There are $144(k+1)$ of these.
2) $m(t, j)$: the $t$-th move is $j \in M'$, for $t = 1..k$. There are $10k$ of these.

**constraints**
1. Start state: $x(0, p, c)$ if $s_0(p) = c$, otherwise $\neg x(0, p, c)$, for each $p, c$.
2. Goal state: $x(k, p, c)$ if $s^*(p) = c$, otherwise $\neg x(k, p, c)$, for each $p, c$.
3. Exactly one move per step, for each $t$:
   - at least one: $\bigvee_{j \in M'} m(t, j)$
   - at most one, as pairwise clauses: $\neg m(t, i) \lor \neg m(t, j)$ for all $i < j$
4. The chosen move determines the next state:
   $m(t, j) \Rightarrow \big(x(t, p, c) \Leftrightarrow x(t-1, \pi_j(p), c)\big)$ for each $t, j, p, c$.
   In CNF this is two clauses:
   - $\neg m(t,j) \lor \neg x(t-1, \pi_j(p), c) \lor x(t, p, c)$
   - $\neg m(t,j) \lor x(t-1, \pi_j(p), c) \lor \neg x(t, p, c)$

**basic usage:
```
python3 solve.py [--solver SOLVER] [--print-cnf] [--stats] [--experiments] [instance]
```
the instance can be one of:
- easy.in
- medium.in
- hard.in
- unsatisfiable.in


## Experiments
`python3 solve.py --experiments` solves the `hard.in` cube with $k = 1, \dots, 14$ and measures
the time of each run. For $k \le 10$ the answer is UNSAT, and for $k \ge 11$ it is SAT.



