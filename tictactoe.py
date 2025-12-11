import copy

X = "X"
O = "O"
EMPTY = None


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
    X always goes first. If counts equal -> X, else O.
    """
    x_count = 0
    o_count = 0
    for row in board:
        for cell in row:
            if cell == X:
                x_count += 1
            elif cell == O:
                o_count += 1

    return X if x_count == o_count else O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    if terminal(board):
        return set()

    possible = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible.add((i, j))
    return possible


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    Does not mutate original board.
    Raises Exception for invalid action.
    """
    i, j = action
    if i not in range(3) or j not in range(3):
        raise Exception("Invalid action: out of range")

    if board[i][j] != EMPTY:
        raise Exception("Invalid action: cell not empty")

    new_board = copy.deepcopy(board)
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one (X or O).
    Otherwise returns None.
    """
    # Check rows
    for i in range(3):
        if board[i][0] is not None and board[i][0] == board[i][1] == board[i][2]:
            return board[i][0]

    # Check columns
    for j in range(3):
        if board[0][j] is not None and board[0][j] == board[1][j] == board[2][j]:
            return board[0][j]

    # Check diagonals
    if board[0][0] is not None and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] is not None and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]

    return None


def terminal(board):
    """
    Returns True if game is over (win or tie), else False.
    """
    if winner(board) is not None:
        return True

    # If any empty cell, not terminal
    for row in board:
        for cell in row:
            if cell == EMPTY:
                return False
    return True


def utility(board):
    """
    Returns 1 if X has won the board, -1 if O has won, 0 otherwise.
    Assumes board is terminal.
    """
    win = winner(board)
    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action (i, j) for the current player on the board.
    If board is terminal, returns None.
    Uses minimax with alpha-beta pruning.
    """

    if terminal(board):
        return None

    current = player(board)

    # Helper functions
    def max_value(state, alpha, beta):
        if terminal(state):
            return utility(state)
        v = float("-inf")
        for action in actions(state):
            v = max(v, min_value(result(state, action), alpha, beta))
            alpha = max(alpha, v)
            if alpha >= beta:
                break  # beta prune
        return v

    def min_value(state, alpha, beta):
        if terminal(state):
            return utility(state)
        v = float("inf")
        for action in actions(state):
            v = min(v, max_value(result(state, action), alpha, beta))
            beta = min(beta, v)
            if alpha >= beta:
                break  # alpha prune
        return v

    best_action = None

    if current == X:
        best_val = float("-inf")
        alpha = float("-inf")
        beta = float("inf")
        for action in actions(board):
            val = min_value(result(board, action), alpha, beta)
            if val > best_val:
                best_val = val
                best_action = action
            alpha = max(alpha, best_val)
            if alpha >= beta:
                break
    else:  # current == O
        best_val = float("inf")
        alpha = float("-inf")
        beta = float("inf")
        for action in actions(board):
            val = max_value(result(board, action), alpha, beta)
            if val < best_val:
                best_val = val
                best_action = action
            beta = min(beta, best_val)
            if alpha >= beta:
                break

    return best_action
