
#turn the instances into CNF clauses, aka can we solve this scrambeled cube in k moves

from cube_rules import *

number_of_moves = len(move_list)

n_options = number_of_moves + 1  #+1 for no more moves

#number of the variable compare(t,j) = move number t is move j
def compare(t,j,k):
    return 1 + (k + 1) * 144 + (t - 1) * n_options + j

def encode(k, state):
    cnf_clauses = []
    pass

def to_dimacs(no_vars, cnf_clauses):
    dimacs = f"p cnf {no_vars} {len(cnf_clauses)}\n"
    for clause in cnf_clauses:
        dimacs+=" ".join(str(literal) for literal in clause) + " 0\n"
    return dimacs


def decode(k, true_variables):
    moves = []
    for i in range(1, k+1):
        for j in range(number_of_moves):
            if compare(i, j, k) in true_variables:
                moves.append(move_list[j])
    return moves
    




