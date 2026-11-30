#solve the SAT instance
from cube_rules import *
from encode import *
import time
import argparse
import subprocess
import sys
import os
#read the instances:
#figure out if its scramble moves or a cube state after the value of k moves
def read_instance(instance_path):
    lines = []
    for line in open(instance_path):
        line = line.strip()
        if line:
            lines.append(line)
    k = int(lines[0])
    cube = lines[1] if len(lines[1]) > 1 else ""

    if len(cube) == 24 and all(sticker in faces for sticker in cube):
        state = cube
    else:
        for move in cube.split():
            if move not in move_list:
                sys.exit("bad move")
        state = apply_list_of_moves(solved,cube.split())

    #checking the cube state is valid
    for f in faces:
        if state.count(f) != 4:
            sys.exit("faulty sticker count")
    for c in fixed_corner:
        if state[c] != solved[c]:
            sys.exit("faulty corner placement")
    return k,state

#find the glucose solver in the folder
def find_glucose():
    current_repo = os.path.dirname(os.path.abspath(__file__))
    for name in ("glucose-simp", "glucose"):
        path = os.path.join(current_repo, "..","glucose", "build", name)
        if os.path.isfile(path):
            return path
    return "glucose"


#build formula to formula.cnf
#run glucose on the formula
#if unsat return none, if sat -> read back the true variables, decode them into cube moves
#check the moves solve the cube, and return the moves

def solve_sat(k, state,glucose,print_cnf=False,stats=False ):
    vars, cnf_clauses = encode(k,state)

    dimacs = to_dimacs(vars,cnf_clauses)

    if print_cnf:
        print(dimacs)
    cnf_file = "formula.cnf"
    with open(cnf_file, "w") as file:
        file.write(dimacs)

    start = time.time()
    result = subprocess.run([glucose, "-model", f"-verb={1 if stats else 0}", cnf_file],capture_output=True, text=True)

    seconds = time.time() - start
    if stats:
        print(f"glucose runtime:{seconds} for {vars} variables, and {len(cnf_clauses)} clauses")
        for line in result.stdout.splitlines():
            if line.startswith("c"):
                print(line)

    if "s UNSATISFIABLE" in result.stdout:
        return None
    if "s SATISFIABLE" not in result.stdout:
        sys.exit("bad output from glucose" + result.stdout+ result.stderr)

    true_vars = set()
    for line in result.stdout.splitlines():
        if line.startswith("v"):
            for number in line.split()[1:]:
                if int(number) >0:
                    true_vars.add(int(number))

    moves = decode(k, true_vars)

    if apply_list_of_moves(state,moves) != solved:
        sys.exit("the decoded moves dont solve the cube")

    return moves

#testing out different k values or hard.in
def experiments(glucose):
    print("instance/hard.in with differnt value of k")
    print(" k | result | time (s)")
    _,state = read_instance("instances/hard.in")
    for k in range(1,15):
        start = time.time()
        moves = solve_sat(k, state, glucose)
        print(f"{k} | {"UNSAT" if moves is None else "SAT"} | {time.time()-start:.2f}")

def main():
    parser = argparse.ArgumentParser(description="is a 2x2 rubiks cube state k solvable")
    parser.add_argument("instance", nargs="?")
    parser.add_argument("--solver", default=find_glucose())
    parser.add_argument("--print-cnf", action="store_true")
    parser.add_argument("--stats", action="store_true")
    parser.add_argument("--experiments", action="store_true")

    args = parser.parse_args()

    if args.experiments:
        experiments(args.solver)
        return

    if not args.instance:
        parser.error("either add an instance or --experiments")
        return

    k, state = read_instance(args.instance)
    print(f"scrambeled cube: \n {cool_output(state)} \n")

    moves = solve_sat(k,state,args.solver, args.print_cnf, args.stats)

    if moves is None:
        print("no solution with k moves")
    elif not moves:
        print("cube already solved")
    else:
        print(f"solution in {len(moves)} moves:{' '.join(moves)}")

if __name__ == "__main__":
    main()