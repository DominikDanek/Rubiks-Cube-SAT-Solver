#cube rules 2x2 rubiks cube
"""
cube layout
                U
              | 0  1|
              | 2  3|
        |16 17| 8  9| 4  5|20 21|    L F R B
        |18 19|10 11| 6  7|22 23|
              |12 13|
              |14 15|
                D

"""
faces = ['U', 'D', 'L', 'R', 'F', 'B']

solved = "UUUUDDDDLLLRRRFFFBBB"

fixed_corner = [14, 18, 23]

quarter_turns = {
    "U": [2, 3, 0, 1, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
    "R": [0, 9, 16, 17, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 20, 21, 22, 23, 2, 3, 18, 19],
    "F": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
}



moves={}
for colour, q in quarter_turns.items():
    moves[colour] = q
    moves[colour+"'"] = [q.index(i) for i in range(24)]
    moves[colour+"2"] = [q[q.index(i)] for i in range(24)]
move_list = list(moves)


def apply_move(state, move):
    table = moves[move]
    return "".join(state[table[i]] for i in range(24))

def apply_list_of_moves(state, moves):
    for move in moves:
        state = apply_move(state, move)
    return state

def cool_output(state):
    return f"""
               | {state[0]} {state[1]}|
               | {state[2]} {state[3]}|
        {state[16]} {state[17]}  {state[8]} {state[9]}  {state[4]} {state[5]}  {state[20]} {state[21]}
        {state[18]} {state[19]}  {state[10]} {state[11]}  {state[6]} {state[7]}  {state[22]} {state[23]}
               | {state[12]} {state[13]}|
               | {state[14]} {state[15]}|
    """
    

