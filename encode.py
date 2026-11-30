
#turn the instances into CNF clauses, aka can we solve this scrambeled cube in k moves

from cube_rules import *

number_of_moves = len(move_list)

n_options = number_of_moves + 1  #+1 for no more moves

iden = list(range(24)) #move table

#number of the variable compare(t,j) = move number t is move j
def m(t,j,k):
    return 1 + (k + 1) * 144 + (t - 1) * n_options + j

#at time t does sticker p have colour c
def x(t,p,c):
    return 1 + t * 144 + p * 6 + c

def encode(k, state):
    cnf_clauses = []

    #for every sticker and colour, determining if this sticker has this colour or not
    for t,s in (0,state), (k,solved):
        for p in range(24):
            for c in range(6):
                if s[p] == faces[c]:
                    cnf_clauses.append([x(t,p,c)])
                else:
                    cnf_clauses.append([-x(t,p,c)])

    for t in range(1,k+1):
        #exactly one move option per step
        cnf_clauses.append([m(t,j,k) for j in range(n_options)])
        for j1 in range(n_options):
            for j2 in range(1+j1, n_options):
                cnf_clauses.append([-m(t,j1,k),-m(t,j2,k)])

        #chosen move decides next state
        #for every move j, sticker p, and colour p
        for j in range(n_options):
            table = iden if j == number_of_moves else moves[move_list[j]]
            for p in range(24):
                for c in range(6):
                    cnf_clauses.append([-m(t,j,k),-x(t-1,table[p],c),x(t,p,c)])
                    cnf_clauses.append([-m(t,j,k),x(t-1,table[p],c),-x(t,p,c)])
        n_vars = (k+1) * 144 + k * n_options
        
    return n_vars, cnf_clauses

#make cnf clauses in glucose readable format (dimacs)
def to_dimacs(n_vars, cnf_clauses):
    dimacs = f"p cnf {n_vars} {len(cnf_clauses)}\n"
    for clause in cnf_clauses:
        dimacs+=" ".join(str(literal) for literal in clause) + " 0\n"
    return dimacs

#decode glucose output into human readable cube moves
def decode(k, true_variables):
    moves = []
    for i in range(1, k+1):
        for j in range(number_of_moves):
            if m(i, j, k) in true_variables:
                moves.append(move_list[j])
    return moves
    




