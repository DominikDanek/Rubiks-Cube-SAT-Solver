
#turn the instances into CNF clauses, aka can we solve this scrambeled cube in k moves

from cube_rules import *

number_of_moves = len(move_list)

n_options = number_of_moves + 1  #+1 for no more moves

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
    for i in range(k):
        for j in range(n_options):
            if (i * n_options+i) in true_variables:
                if j < number_of_moves:
                    moves.append(move_list[j])
                break
    return moves
    




