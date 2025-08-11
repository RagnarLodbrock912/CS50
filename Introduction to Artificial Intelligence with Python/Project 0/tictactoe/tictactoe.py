"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None
BOARD_LENGTH = 3
GOAL_COMBINATIONS = [
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)],
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)]
]


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    count = 0

    for i in range(BOARD_LENGTH):
        for j in range(BOARD_LENGTH):
            if board[i][j] == X or board[i][j] == O:
                count += 1
    return X if count % 2 == 0 else O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    actions = set()

    for i in range(BOARD_LENGTH):
        for j in range(BOARD_LENGTH):
            if board[i][j] == EMPTY:
                actions.add((i, j))
    
    return actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    new_board = copy.deepcopy(board)
    av_actions = actions(new_board)

    if action not in av_actions:
        raise Exception("Invalid action")

    cur_player = player(new_board)
    new_board[action[0]][action[1]] = cur_player
    return new_board

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for combo in GOAL_COMBINATIONS:
        cells = [board[i][j] for i, j in combo]
        if cells == [X, X, X]:
            return X
        if cells == [O, O, O]:
            return O
    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    return winner(board) is not None or len(actions(board)) == 0


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    win = winner(board)

    if win == None:
        return 0

    return 1 if win == X else -1

def max_value(state):
    if terminal(state):
        return utility(state)
    v = -math.inf
    for action in actions(state):
        v = max(v, min_value(result(state, action)))
        if v == 1:
            return v
    return v

def min_value(state):
    if terminal(state):
        return utility(state)
    v = math.inf
    for action in actions(state):
        v = min(v, max_value(result(state, action)))
        if v == -1:
            return v
    return v

def minimax(board):
    if terminal(board):
        return None

    cur_player = player(board)
    av_actions = list(actions(board))

    best_action = None

    if cur_player == X:
        best_score = -math.inf
        for action in av_actions:
            score = min_value(result(board, action))
            if score > best_score:
                best_score = score
                best_action = action
    else:
        best_score = math.inf
        for action in av_actions:
            score = max_value(result(board, action))
            if score < best_score:
                best_score = score
                best_action = action

    return best_action
