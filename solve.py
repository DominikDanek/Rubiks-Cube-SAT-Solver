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
        if line:
            lines.append(line)
    k = lines[0]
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



def solve_sat(k, state,print_cnf=False,stats=False ):
    vars, cnf_clauses = encode

