
#turn the instances into CNF clauses, aka can we solve this scrambeled cube in k moves

from cube_rules import *

number_of_moves = len(move_list)

n_options = number_of_moves + 1  #+1 for no more moves

#number of the variable compare(t,j) = move number t is move j
def m(t,j,k):
    return 1 + (k + 1) * 144 + (t - 1) * n_options + j

#at time t does sticker t have colour c
def x(t,p,c):
    return 1 + t * 144 + p * 6 + c

def encode(k, state):
    cnf_clauses = []
    pass

def to_dimacs(n_vars, cnf_clauses):
    dimacs = f"p cnf {n_vars} {len(cnf_clauses)}\n"
    for clause in cnf_clauses:
        dimacs+=" ".join(str(literal) for literal in clause) + " 0\n"
    return dimacs


def decode(k, true_variables):
    moves = []
    for i in range(1, k+1):
        for j in range(number_of_moves):
            if m(i, j, k) in true_variables:
                moves.append(move_list[j])
    return moves
    




