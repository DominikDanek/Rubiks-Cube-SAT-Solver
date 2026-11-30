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




