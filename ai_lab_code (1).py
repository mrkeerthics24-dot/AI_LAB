# ============================================================
# Program 1a: Vacuum Cleaner Agent
# ============================================================

# Define the Vacuum Cleaner Agent Function
def vacuum_agent(room_a_status, room_b_status, initial_position):
    # Initialize the state of the environment
    rooms = {
        'A': room_a_status.upper(), 'B': room_b_status.upper()
    }
    current_pos = initial_position.upper()
    actions_taken = []

    # Flag to control the loop execution (simulating the program flow)
    running = True

    while running:
        # Step 1: Check status of the current room
        if rooms[current_pos] == 'DIRTY':
            rooms[current_pos] = 'CLEAN'
            actions_taken.append("SUCK")

        # Step 2: Determine next move based on position
        if current_pos == 'A':
            # If A is clean but B might need checking, move right
            if rooms['B'] == 'DIRTY':
                current_pos = 'B'
                actions_taken.append("MOVE RIGHT")
            else:
                running = False  # Both are clean, stop
        elif current_pos == 'B':
            # If B is clean but A might need checking, move left
            if rooms['A'] == 'DIRTY':
                current_pos = 'A'
                actions_taken.append("MOVE LEFT")
            else:
                running = False  # Both are clean, stop

    # If no actions were required at all
    if not actions_taken:
        actions_str = "No cleaning required"
    else:
        actions_str = " → ".join(actions_taken)

    final_state = f"A = {rooms['A']}, B = {rooms['B']}"
    return actions_str, final_state


# Define the 8 Test Cases
test_cases = [
    {"id": "TC1", "A": "DIRTY", "B": "CLEAN", "pos": "A"},
    {"id": "TC2", "A": "CLEAN", "B": "DIRTY", "pos": "A"},
    {"id": "TC3", "A": "DIRTY", "B": "DIRTY", "pos": "A"},
    {"id": "TC4", "A": "CLEAN", "B": "CLEAN", "pos": "A"},
    {"id": "TC5", "A": "CLEAN", "B": "DIRTY", "pos": "B"},
    {"id": "TC6", "A": "DIRTY", "B": "CLEAN", "pos": "B"},
    {"id": "TC7", "A": "DIRTY", "B": "DIRTY", "pos": "B"},
    {"id": "TC8", "A": "CLEAN", "B": "CLEAN", "pos": "B"},
]

# Run and Print the Results in a Clean Table Format
print(f"{'Test':<6}{'Room A':<8}{'Room B':<8}{'Start Pos':<12}{'Expected Actions':<30}{'Final State'}")
print("-" * 80)

for tc in test_cases:
    actions, final_state = vacuum_agent(tc["A"], tc["B"], tc["pos"])
    print(f"{tc['id']:<6}{tc['A']:<8}{tc['B']:<8}{tc['pos']:<12}{actions:<30}{final_state}")


# ============================================================
# Program 1b: Tic Tac Toe
# ============================================================

import sys
from IPython.display import clear_output


def create_board():
    """Create empty 3x3 board"""
    return [[' ' for _ in range(3)] for _ in range(3)]


def display_board(board):
    """Display the current board"""
    print("\n")
    for i, row in enumerate(board):
        print(" " + " | ".join(row) + " ")
        if i < 2:
            print("---+---+---")
    print("\n")


def is_move_valid(board, row, col):
    """Is the move valid?"""
    if 0 <= row <= 2 and 0 <= col <= 2:
        return board[row][col] == ' '
    return False


def check_win(board, player):
    """Did player win?"""
    # Check rows and columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)) or all(board[j][i] == player for j in range(3)):
            return True
    # Check diagonals
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True
    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True
    return False


def is_board_full(board):
    """Is board full?"""
    return all(cell != ' ' for row in board for cell in row)


def minimax(board, depth, is_maximizing):
    """Minimax finds best move"""
    if check_win(board, 'O'):
        return 10 - depth
    if check_win(board, 'X'):
        return depth - 10
    if is_board_full(board):
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for r in range(3):
            for c in range(3):
                if board[r][c] == ' ':
                    board[r][c] = 'O'
                    score = minimax(board, depth + 1, False)
                    board[r][c] = ' '
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for r in range(3):
            for c in range(3):
                if board[r][c] == ' ':
                    board[r][c] = 'X'
                    score = minimax(board, depth + 1, True)
                    board[r][c] = ' '
                    best_score = min(score, best_score)
        return best_score


def find_best_move(board):
    """Finds the optimal move for 'O' using minimax"""
    best_score = -float('inf')
    move = (-1, -1)
    for r in range(3):
        for c in range(3):
            if board[r][c] == ' ':
                board[r][c] = 'O'
                score = minimax(board, 0, False)
                board[r][c] = ' '
                if score > best_score:
                    best_score = score
                    move = (r, c)
    return move


def play_game():
    board = create_board()
    while True:
        # --- HUMAN TURN (X) ---
        clear_output(wait=True)
        display_board(board)
        print("Your Turn (X)")

        # Keep asking until move is valid
        while True:
            try:
                move_input = input("Enter row and col (0-2) separated by space (e.g., 0 2): ")
                row, col = map(int, move_input.split())
                if is_move_valid(board, row, col):
                    break
                else:
                    print("Invalid move! Slot already taken or out of bounds. Try again.")
            except ValueError:
                print("Invalid input format. Please enter two numbers between 0 and 2.")

        # Put X on board
        board[row][col] = 'X'

        # Did X win?
        if check_win(board, 'X'):
            clear_output(wait=True)
            display_board(board)
            print("GAME OVER: You (X) won!")
            break

        # Is board full?
        if is_board_full(board):
            clear_output(wait=True)
            display_board(board)
            print("GAME OVER: DRAW!")
            break

        # --- COMPUTER TURN (O) ---
        clear_output(wait=True)
        display_board(board)
        print("Computer (O) is thinking...")

        # Minimax finds best move & Put O on board
        comp_row, comp_col = find_best_move(board)
        board[comp_row][comp_col] = 'O'

        # Did O win?
        if check_win(board, 'O'):
            clear_output(wait=True)
            display_board(board)
            print("GAME OVER: Computer (O) wins!")
            break

        # Is board full?
        if is_board_full(board):
            clear_output(wait=True)
            display_board(board)
            print("GAME OVER: DRAW!")
            break


# Run the game loop
play_game()


# ============================================================
# Program 2: 8 Puzzle using Depth First Search (DFS)
# ============================================================

def print_board(state_tuple):
    """Prints a flat 9-value tuple as a 3x3 grid layout."""
    for i in range(0, 9, 3):
        print("\t" + " ".join(str(tile) if tile != 0 else "_" for tile in state_tuple[i:i+3]))
    print()


def get_neighbors(state):
    """Generates all legal adjacent states by moving the blank tile (0)."""
    neighbors = []
    blank_idx = state.index(0)

    # Calculate row and column in a 3x3 grid (0-indexed)
    r, c = divmod(blank_idx, 3)

    # Define legal movements for the blank spot: Up, Down, Left, Right
    moves = []
    if r > 0: moves.append((-1, 0))  # Up
    if r < 2: moves.append((1, 0))   # Down
    if c > 0: moves.append((0, -1))  # Left
    if c < 2: moves.append((0, 1))   # Right

    # Generate new states
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        new_blank_idx = nr * 3 + nc

        # Convert tuple to mutable list to swap elements
        new_state = list(state)
        new_state[blank_idx], new_state[new_blank_idx] = new_state[new_blank_idx], new_state[blank_idx]
        neighbors.append(tuple(new_state))

    return neighbors


def dfs(start, goal):
    """Solves the 8-puzzle problem using Depth-First Search (DFS)."""
    # Stack stores tuples of: (current_state, path_history)
    stack = [(start, [start])]
    visited = set()

    while stack:
        # Pop the most recently added state (LIFO)
        current_state, path = stack.pop()

        # Check if goal is reached
        if current_state == goal:
            return path

        # Skip if already visited
        if current_state in visited:
            continue

        # Mark state as visited
        visited.add(current_state)

        # Generate legal moves and push onto stack if unvisited
        for neighbor in get_neighbors(current_state):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))

    return None


def run_test_case(tc_id, start, goal, description):
    """Helper to run a test case and format the output smoothly."""
    print("=" * 60)
    print(f"RUNNING {tc_id}: {description}")
    print("=" * 60)

    path = dfs(start, goal)
    if path:
        print(f"Solution found! Moves: {len(path) - 1}\n")
        for step, state in enumerate(path):
            print(f"Step {step}:")
            print_board(state)
    else:
        print("No solution found; DFS exhausted all reachable states.\n")


# --- Define the Shared Goal State ---
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# --- Execute All 5 Test Cases from the Document ---
# TC1 – Initial state is the goal
run_test_case("TC1", (1, 2, 3, 4, 5, 6, 7, 8, 0), GOAL, "Initial state is already the goal")

# TC2 – One move required
run_test_case("TC2", (1, 2, 3, 4, 5, 6, 7, 0, 8), GOAL, "One move required")

# TC3 – Two moves required
run_test_case("TC3", (1, 2, 3, 4, 0, 6, 7, 5, 8), GOAL, "Two moves required")

# TC4 – Unsolvable parity
run_test_case("TC4", (1, 2, 3, 4, 5, 6, 8, 7, 0), GOAL, "Unsolvable parity state")

# TC5 – Different valid configuration
run_test_case("TC5", (1, 2, 3, 5, 0, 6, 4, 7, 8), GOAL, "Different valid configuration (Non-optimal DFS path)")


# ============================================================
# Program 3: A* Search Algorithm
# ============================================================

import heapq

# --- Board Configurations from your Document (Pages 6 & 7) ---
INITIAL_STATE = ((2, 8, 3),
                 (1, 6, 4),
                 (0, 7, 5))  # 0 represents the blank space

GOAL_STATE = ((1, 2, 3),
              (8, 0, 4),
              (7, 6, 5))


def print_board(state):
    """Prints a 3x3 puzzle state using a readable grid layout."""
    for row in state:
        print("\t" + " ".join(str(tile) if tile != 0 else "_" for tile in row))
    print()


def find_blank(state):
    """Locates the row and column index of the empty space (0)."""
    for r in range(3):
        for c in range(3):
            if state[r][c] == 0:
                return r, c


def get_neighbors(state):
    """Generates valid adjacent board arrangements by moving the blank spot."""
    neighbors = []
    r, c = find_blank(state)

    # Valid directions: Up, Down, Left, Right
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            # Convert to mutable lists to modify values
            new_board = [list(row) for row in state]

            # Swap blank space with the chosen number tile
            new_board[r][c], new_board[nr][nc] = new_board[nr][nc], new_board[r][c]

            # Convert back to immutable tuple of tuples for hashing
            neighbors.append(tuple(tuple(row) for row in new_board))

    return neighbors


# --- Case 1: Misplaced Tiles Heuristic ---
def heuristic_misplaced_tiles(state, goal):
    """Counts how many numbered tiles are sitting in incorrect grid positions."""
    count = 0
    for r in range(3):
        for c in range(3):
            if state[r][c] != 0 and state[r][c] != goal[r][c]:
                count += 1
    return count


# --- Case 2: Manhattan Distance Heuristic ---
def heuristic_manhattan_distance(state, goal):
    """Calculates the combined total distance tiles must slide to reach their goal."""
    goal_map = {}
    for r in range(3):
        for c in range(3):
            goal_map[goal[r][c]] = (r, c)

    total_distance = 0
    for r in range(3):
        for c in range(3):
            tile = state[r][c]
            if tile != 0:
                goal_r, goal_c = goal_map[tile]
                total_distance += abs(r - goal_r) + abs(c - goal_c)
    return total_distance


# --- Core A* Search Execution ---
def a_star_search(initial, goal, heuristic_type="manhattan"):
    """Solves the 8-puzzle configuration using the targeted A* strategy."""
    # Priority Queue stores: (f_score, g_score, current_state, path_list)
    open_set = []

    if heuristic_type == "misplaced":
        h_score = heuristic_misplaced_tiles(initial, goal)
    else:
        h_score = heuristic_manhattan_distance(initial, goal)

    # Push initial state to queue
    heapq.heappush(open_set, (h_score, 0, initial, [initial]))
    visited = set()

    while open_set:
        f, g, current, path = heapq.heappop(open_set)

        if current in visited:
            continue
        visited.add(current)

        # Stop search when goal match is confirmed
        if current == goal:
            return path, len(visited)

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                g_new = g + 1  # Increment actual path depth cost

                if heuristic_type == "misplaced":
                    h_new = heuristic_misplaced_tiles(neighbor, goal)
                else:
                    h_new = heuristic_manhattan_distance(neighbor, goal)

                f_new = g_new + h_new
                heapq.heappush(open_set, (f_new, g_new, neighbor, path + [neighbor]))

    return None, len(visited)


def run_lab_case(heuristic_choice):
    """Wraps solution discovery and cleanly reports structural progress output."""
    print("=" * 50)
    print(f"RUNNING A* SEARCH | HEURISTIC: {heuristic_choice.upper()}")
    print("=" * 50)

    path, nodes_visited = a_star_search(INITIAL_STATE, GOAL_STATE, heuristic_type=heuristic_choice)

    if path:
        print(f"Success! Goal reached in {len(path) - 1} moves.")
        print(f"Total states evaluated: {nodes_visited}\n")
        for step, state in enumerate(path):
            print(f"Step {step}:")
            print_board(state)
    else:
        print("This specific layout cannot be solved.")


# --- Run Both Lab Exercises ---
run_lab_case(heuristic_choice="misplaced")
run_lab_case(heuristic_choice="manhattan")


# ============================================================
# Program 4: Hill Climbing for N-Queens
# ============================================================

import random


def create_board(state, n):
    """Generates a text-based grid visual representation of the board."""
    board_lines = []
    for r in range(n):
        row_str = ""
        for c in range(n):
            if state[c] == r:
                row_str += "Q "
            else:
                row_str += ". "
        board_lines.append(row_str)
    return "\n".join(board_lines)


def count_conflicts(state, n):
    """Calculates the number of attacking pairs of queens (sharing row or diagonal)."""
    conflicts = 0
    for i in range(n):
        for j in range(i + 1, n):
            # Check if they are in the same row
            if state[i] == state[j]:
                conflicts += 1
            # Check if they are on the same diagonal
            elif abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1
    return conflicts


def get_best_neighbor(state, n):
    """Generates all neighbors by moving one queen in its column and finds the best choice."""
    current_conflicts = count_conflicts(state, n)
    best_state = list(state)
    best_conflicts = current_conflicts

    # Iterate through each column
    for col in range(n):
        original_row = state[col]

        # Try moving the queen to every other row in this column
        for row in range(n):
            if row == original_row:
                continue

            # Create a neighbor state
            neighbor = list(state)
            neighbor[col] = row
            neighbor_conflicts = count_conflicts(neighbor, n)

            # If this neighbor is strictly better, keep track of it
            if neighbor_conflicts < best_conflicts:
                best_conflicts = neighbor_conflicts
                best_state = neighbor

    return best_state, best_conflicts


def solve_n_queens(n):
    """Main function executing the hill climbing flow with random restarts."""
    # Step 1 & 2: Validate Input
    if n < 1:
        print("Display invalid input")
        return

    # Step 3: Initialize State (Random arrangement: one queen per column)
    # The state list stores the row index for the queen in each column index.
    current_state = [random.randint(0, n - 1) for _ in range(n)]

    print("Initial Board:")
    print(create_board(current_state, n))
    print(f"\nNumber of attacking pairs: {count_conflicts(current_state, n)}\n")
    print("Applying Hill Climbing...\n")

    while True:
        current_conflicts = count_conflicts(current_state, n)

        # Step 5: Check Goal
        if current_conflicts == 0:
            print("Solution Found!\n")
            print("Final Board:")
            print(create_board(current_state, n))
            print(f"\nNumber of attacking pairs: {current_conflicts}")
            return

        # Step 6 & 7: Generate and evaluate neighbors
        next_state, next_conflicts = get_best_neighbor(current_state, n)

        # Step 8: Handle local minimum/shoulder (No better neighbor available)
        if next_conflicts >= current_conflicts:
            # Restart with a new random arrangement
            current_state = [random.randint(0, n - 1) for _ in range(n)]
        else:
            # Move to the better neighbor
            current_state = next_state


# --- Run the Algorithm ---
# Set the number of queens (N)
N = 4
solve_n_queens(N)


# ============================================================
# Program 5: Simulated Annealing for 8-Queens
# ============================================================

import random
import math


# 1. Initialize a random board with exactly one queen per column
def generate_initial_board():
    """
    Creates an initial board state.
    Represented as a list of 8 integers where the index is the column
    and the value is the row position of the queen (0 to 7).
    """
    return [random.randint(0, 7) for _ in range(8)]


# 2. Calculate conflicts (Cost Function)
def calculate_conflicts(board):
    """
    Counts the number of pairs of queens attacking each other.
    Since there is only one queen per column, we check rows and diagonals.
    """
    conflicts = 0
    n = len(board)
    for i in range(n):
        for j in range(i + 1, n):
            # Check if they share the same row
            if board[i] == board[j]:
                conflicts += 1
            # Check if they share the same diagonal
            if abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1
    return conflicts


# 3. Generate a neighboring board
def get_neighbor(board):
    """
    Randomly selects one column and moves its queen to another row
    within the same column to create a neighboring state.
    """
    neighbor = list(board)
    col = random.randint(0, 7)
    current_row = board[col]

    # Pick a new row that is different from the current row
    new_row = random.randint(0, 7)
    while new_row == current_row:
        new_row = random.randint(0, 7)

    neighbor[col] = new_row
    return neighbor


# 4. Print the chessboard visually
def print_board(board):
    """
    Helper function to print the 8x8 board visually in the notebook output.
    """
    for row in range(8):
        line = ""
        for col in range(8):
            if board[col] == row:
                line += "Q "
            else:
                line += ". "
        print(line)
    print()


# Simulated Annealing Algorithm Flow
def simulated_annealing(initial_temp=10.0, cooling_rate=0.95, max_iterations=5000):
    # Step 1 & 2: Initialize random board and calculate initial conflicts
    current_board = generate_initial_board()
    current_conflicts = calculate_conflicts(current_board)
    T = initial_temp
    iteration = 0

    print(f"Starting Simulated Annealing...")
    print(f"Initial Board Conflicts: {current_conflicts}\n")

    # Loop until the goal state (0 conflicts) or stopping condition is reached
    while current_conflicts > 0 and iteration < max_iterations:
        # Step 3: Generate a neighboring board
        neighbor_board = get_neighbor(current_board)
        neighbor_conflicts = calculate_conflicts(neighbor_board)

        # Calculate ΔE = E(new) - E(current)
        delta_E = neighbor_conflicts - current_conflicts

        # Step 4: Decide whether to accept the move
        if delta_E <= 0:
            # Better or equal move: Accept immediately
            current_board = neighbor_board
            current_conflicts = neighbor_conflicts
        else:
            # Worse move: Accept with probability P = e^(-ΔE/T)
            probability = math.exp(-delta_E / T)
            if random.random() < probability:
                current_board = neighbor_board
                current_conflicts = neighbor_conflicts

        # Step 5: Reduce temperature (T = αT) and increment iteration
        T *= cooling_rate
        iteration += 1

        # Optional: Print progress updates every 500 steps to monitor flow
        if iteration % 500 == 0:
            print(f"Iteration {iteration} | Temp: {T:.4f} | Current Conflicts: {current_conflicts}")

    # Final reporting
    if current_conflicts == 0:
        print(f"\nSUCCESS! Solution found in {iteration} iterations.")
        print(f"Final Board Representation (Columns 0-7 rows): {current_board}\n")
        print_board(current_board)
    else:
        print(f"\nFailure. Reached max iterations without finding a perfect solution.")
        print(f"Best solution found had {current_conflicts} conflicts.")


# Run the program directly in your Jupyter cell
simulated_annealing(initial_temp=50.0, cooling_rate=0.99, max_iterations=10000)


# ============================================================
# Program 6: Propositional Logic - Entailment by Truth Table
# ============================================================

# 1. Define Propositional Logic Symbols and Sentences
# We represent symbols as strings: 'P', 'Q', 'R'
# A model is represented as a dictionary, e.g., {'P': True, 'Q': False, 'R': True}
def pl_true(sentence, model):
    """
    Evaluates whether a propositional logic sentence holds true within a given model.
    Supported operations:
      Atom: 'P'
      Negation: ('NOT', expr)
      Conjunction: ('AND', expr1, expr2)
      Disjunction: ('OR', expr1, expr2)
      Implication: ('IMPLIES', expr1, expr2)
    """
    if isinstance(sentence, str):
        return model[sentence]

    op = sentence[0]

    if op == 'NOT':
        return not pl_true(sentence[1], model)
    elif op == 'AND':
        return pl_true(sentence[1], model) and pl_true(sentence[2], model)
    elif op == 'OR':
        return pl_true(sentence[1], model) or pl_true(sentence[2], model)
    elif op == 'IMPLIES':
        # P => Q is equivalent to (not P or Q)
        return (not pl_true(sentence[1], model)) or pl_true(sentence[2], model)
    else:
        raise ValueError(f"Unknown operator: {op}")


# 2. Implement the Truth-Table Enumeration Algorithm
def tt_entails(KB, alpha):
    """
    Determines if the Knowledge Base (KB) entails the query sentence (alpha).
    Inputs:
      KB: A sentence in propositional logic representing the whole knowledge base
      alpha: The query sentence in propositional logic
    """
    # Extract all unique propositional symbols from both KB and alpha
    def get_symbols(expr):
        if isinstance(expr, str):
            return {expr}
        symbols = set()
        for sub_expr in expr[1:]:
            symbols.update(get_symbols(sub_expr))
        return symbols

    symbols = list(get_symbols(KB).union(get_symbols(alpha)))
    return tt_check_all(KB, alpha, symbols, {})


def tt_check_all(KB, alpha, symbols, model):
    """Recursive helper function that evaluates all combinations of truth values."""
    if not symbols:  # Base case: EMPTY?(symbols)
        if pl_true(KB, model):
            return pl_true(alpha, model)
        else:
            return True  # when KB is false, always return true
    else:
        P = symbols[0]
        rest = symbols[1:]

        # Check both branches: P = True AND P = False
        model_true = model.copy()
        model_true[P] = True

        model_false = model.copy()
        model_false[P] = False

        return (tt_check_all(KB, alpha, rest, model_true) and
                tt_check_all(KB, alpha, rest, model_false))


# 3. Set up the specific KB from the problem statement
# KB = (Q => P) AND (P => NOT Q) AND (Q OR R)
kb_sentence = (
    'AND',
    ('IMPLIES', 'Q', 'P'),
    ('AND',
     ('IMPLIES', 'P', ('NOT', 'Q')),
     ('OR', 'Q', 'R'))
)

# Define the queries from parts (ii), (iii), and (iv)
query_ii = 'R'                          # Does KB entail R?
query_iii = ('IMPLIES', 'R', 'P')       # Does KB entail R -> P?
query_iv = ('IMPLIES', 'Q', 'R')        # Does KB entail Q -> R?

# 4. Execute and print results
print("--- Propositional Entailment Results ---")
print(f"ii)  Does KB entail R?   -> {tt_entails(kb_sentence, query_ii)}")
print(f"iii) Does KB entail R->P? -> {tt_entails(kb_sentence, query_iii)}")
print(f"iv)  Does KB entail Q->R? -> {tt_entails(kb_sentence, query_iv)}")


# ============================================================
# Program 7: Unification in First Order Logic
# ============================================================

def is_variable(x):
    """Variables are represented as lowercase strings (e.g., 'x', 'y')."""
    return isinstance(x, str) and x.islower()


def is_constant(x):
    """Constants start with an uppercase letter (e.g., 'Apple', 'Riya', 'John')."""
    return isinstance(x, str) and not x.islower()


def get_predicate(expr):
    """Extracts the predicate or function symbol from an expression."""
    return expr[0]


def get_args(expr):
    """Extracts the arguments from an expression."""
    return expr[1:]


def occurs_check(var, x):
    """Checks if a variable occurs in expression x to prevent infinite loops."""
    if var == x:
        return True
    elif isinstance(x, list):
        return any(occurs_check(var, arg) for arg in x)
    return False


def apply_substitution_to_term(subst, term):
    """Applies a substitution dictionary to a term or expression."""
    if is_variable(term) and term in subst:
        return apply_substitution_to_term(subst, subst[term])
    elif isinstance(term, list):
        return [apply_substitution_to_term(subst, t) for t in term]
    return term


def unify(psi1, psi2):
    """
    Unification Algorithm for First-Order Logic.
    Expressions are represented as lists: ['Predicate', arg1, arg2, ...]
    Variables are lowercase strings, Constants/Predicates start with uppercase.
    """
    # Step 1: If psi1 or psi2 is a variable or constant
    if not isinstance(psi1, list) or not isinstance(psi2, list):
        if psi1 == psi2:
            return {}  # NIL (identical)
        elif is_variable(psi1):
            if occurs_check(psi1, psi2):
                return "FAILURE"
            return {psi1: psi2}
        elif is_variable(psi2):
            if occurs_check(psi2, psi1):
                return "FAILURE"
            return {psi2: psi1}
        else:
            return "FAILURE"

    # Step 2: If the initial Predicate/Function symbol in psi1 and psi2 are not the same
    if get_predicate(psi1) != get_predicate(psi2):
        return "FAILURE"

    # Step 3: If psi1 and psi2 have a different number of arguments
    args1 = get_args(psi1)
    args2 = get_args(psi2)
    if len(args1) != len(args2):
        return "FAILURE"

    # Step 4: Set Substitution set (SUBST) to NIL
    subst = {}
    l1 = list(args1)
    l2 = list(args2)

    # Step 5: For i = 1 to the number of elements in psi1
    for i in range(len(l1)):
        # a) Call Unify function with the ith elements
        s = unify(l1[i], l2[i])

        # b) If S = failure then return Failure
        if s == "FAILURE":
            return "FAILURE"

        # c) If S != NIL then apply substitutions
        if s != {}:
            # Apply S to the remainder of both l1 and l2
            l1 = [apply_substitution_to_term(s, arg) for arg in l1]
            l2 = [apply_substitution_to_term(s, arg) for arg in l2]

            # SUBST = APPEND(S, SUBST)
            new_subst = {k: apply_substitution_to_term(s, v) for k, v in subst.items()}
            new_subst.update(s)
            subst = new_subst

    # Step 6: Return SUBST
    return subst


# ==========================================
# Example Usage & Test Cases
# ==========================================
if __name__ == "__main__":
    # Test 1: Standard unification with variables and constants
    # Knows(John, x) and Knows(y, Bill)
    expr1 = ['Knows', 'John', 'x']
    expr2 = ['Knows', 'y', 'Bill']
    print(f"Test 1: {expr1} & {expr2}")
    print("Result:", unify(expr1, expr2), "\n")

    # Test 2: Unification with nested functions
    # Knows(John, x) and Knows(y, Mother(y))
    expr3 = ['Knows', 'John', 'x']
    expr4 = ['Knows', 'y', ['Mother', 'y']]
    print(f"Test 2: {expr3} & {expr4}")
    print("Result:", unify(expr3, expr4), "\n")

    # Test 3: Occurs Check Failure (x cannot equal Mother(x))
    # Knows(x, x) and Knows(y, Mother(y))
    expr5 = ['Knows', 'x', 'x']
    expr6 = ['Knows', 'y', ['Mother', 'y']]
    print(f"Test 3 (Occurs Check): {expr5} & {expr6}")
    print("Result:", unify(expr5, expr6), "\n")

    # Test 4: Predicate Mismatch Failure
    # Likes(John, x) and Hates(John, Apple)
    expr7 = ['Likes', 'John', 'x']
    expr8 = ['Hates', 'John', 'Apple']
    print(f"Test 4 (Predicate Mismatch): {expr7} & {expr8}")
    print("Result:", unify(expr7, expr8), "\n")

    # Test 5: Complex nested unification
    # P(a, g(x, a), f(y)) and P(z, g(f(z), a), z)
    expr9 = ['P', 'a', ['g', 'x', 'a'], ['f', 'y']]
    expr10 = ['P', 'z', ['g', ['f', 'z'], 'a'], 'z']
    print(f"Test 5 (Complex): {expr9} & {expr10}")
    print("Result:", unify(expr9, expr10))


# ============================================================
# Program 8: FOL Forward Reasoning (Forward Chaining)
# ============================================================

import re


def is_variable(term):
    return isinstance(term, str) and term[0].islower()


def parse_atom(atom_str):
    match = re.match(r"(\w+)\((.*)\)", atom_str.strip())
    pred = match.group(1)
    args = [arg.strip() for arg in match.group(2).split(",")]
    return pred, args


def unify(x, y, theta=None):
    if theta is None:
        theta = {}
    if theta == "fail":
        return "fail"
    if x == y:
        return theta
    if is_variable(x):
        return unify_var(x, y, theta)
    if is_variable(y):
        return unify_var(y, x, theta)
    if isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        for xi, yi in zip(x, y):
            theta = unify(xi, yi, theta)
        return theta
    if isinstance(x, str) and "(" in x and isinstance(y, str) and "(" in y:
        p1, a1 = parse_atom(x)
        p2, a2 = parse_atom(y)
        if p1 != p2 or len(a1) != len(a2):
            return "fail"
        return unify(a1, a2, theta)
    return "fail"


def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    if x in theta:
        return unify(var, theta[x], theta)
    new_theta = theta.copy()
    new_theta[var] = x
    return new_theta


def subst(theta, atom_str):
    pred, args = parse_atom(atom_str)
    new_args = []
    for arg in args:
        while arg in theta:
            arg = theta[arg]
        new_args.append(arg)
    return f"{pred}({','.join(new_args)})"


def standardize_variables(rule, counter):
    premises, conclusion = rule
    var_map = {}

    def replace_vars(atom):
        pred, args = parse_atom(atom)
        new_args = []
        for arg in args:
            if is_variable(arg):
                if arg not in var_map:
                    var_map[arg] = f"{arg}_{counter}"
                new_args.append(var_map[arg])
            else:
                new_args.append(arg)
        return f"{pred}({','.join(new_args)})"

    new_premises = [replace_vars(p) for p in premises]
    new_conclusion = replace_vars(conclusion)
    return new_premises, new_conclusion


def match_premises(premises, kb, theta):
    if not premises:
        yield theta
        return
    first, rest = premises[0], premises[1:]
    for fact in kb:
        new_theta = unify(first, fact, theta.copy())
        if new_theta != "fail":
            yield from match_premises(rest, kb, new_theta)


def fol_fc_ask(facts, rules, query):
    kb = set(facts)
    counter = 0

    # Check if query is already in initial facts
    for fact in kb:
        phi = unify(fact, query)
        if phi != "fail":
            return phi

    while True:
        new_facts = set()
        for rule in rules:
            counter += 1
            premises, conclusion = standardize_variables(rule, counter)
            for theta in match_premises(premises, kb, {}):
                q_prime = subst(theta, conclusion)
                if q_prime not in kb and q_prime not in new_facts:
                    new_facts.add(q_prime)
                    print(f"Inferred: {q_prime}")
                    phi = unify(q_prime, query)
                    if phi != "fail":
                        return phi
        if not new_facts:
            return False
        kb.update(new_facts)


# --- Knowledge Base Setup (from your lab slides) ---
facts = [
    "American(Robert)",
    "Enemy(A,America)",
    "Owns(A,T1)",
    "Missile(T1)"
]

rules = [
    (["American(p)", "Weapon(q)", "Sells(p,q,r)", "Hostile(r)"], "Criminal(p)"),
    (["Missile(x)", "Owns(A,x)"], "Sells(Robert,x,A)"),
    (["Missile(x)"], "Weapon(x)"),
    (["Enemy(x,America)"], "Hostile(x)")
]

query = "Criminal(Robert)"

# --- Run Forward Chaining ---
result = fol_fc_ask(facts, rules, query)
print("\nQuery:", query)
print("Result:", "Proved! Substitution:" if result != False else "Not Proved", result)


# ============================================================
# Program 9: FOL Resolution
# ============================================================

import copy


# --- 1. Unification Helper Functions ---
def is_variable(x):
    # Variables are lowercase single letters (e.g., 'x', 'y', 'z', 'w', 'g', 'k')
    return isinstance(x, str) and x.islower() and len(x) == 1


def unify(x, y, subst=None):
    if subst is None:
        subst = {}
    if subst is None:
        return None
    if x == y:
        return subst
    if is_variable(x):
        return unify_var(x, y, subst)
    if is_variable(y):
        return unify_var(y, x, subst)

    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        if x[0] != y[0]:  # Predicate names must match
            return None
        for a, b in zip(x[1:], y[1:]):
            subst = unify(a, b, subst)
            if subst is None:
                return None
        return subst
    return None


def unify_var(var, x, subst):
    if var in subst:
        return unify(subst[var], x, subst)
    if x in subst:
        return unify(var, subst[x], subst)
    new_subst = subst.copy()
    new_subst[var] = x
    return new_subst


def apply_subst(literal, subst):
    neg, pred, args = literal
    new_args = tuple(subst.get(arg, arg) for arg in args)
    return (neg, pred, new_args)


# --- 2. Resolution Step ---
def resolve(ci, cj):
    resolvents = []
    for l1 in ci:
        for l2 in cj:
            # Check for complementary literals: (not P) and (P)
            if l1[0] != l2[0] and l1[1] == l2[1]:
                subst = unify((l1[1],) + l1[2], (l2[1],) + l2[2])
                if subst is not None:
                    new_ci = [apply_subst(lit, subst) for lit in ci if lit != l1]
                    new_cj = [apply_subst(lit, subst) for lit in cj if lit != l2]
                    # Remove duplicate literals in the new clause
                    resolvent = tuple(dict.fromkeys(new_ci + new_cj))
                    resolvents.append((resolvent, subst))
    return resolvents


def format_literal(lit):
    neg, pred, args = lit
    prefix = "¬" if neg else ""
    return f"{prefix}{pred}({','.join(args)})"


def format_clause(clause):
    if not clause:
        return "{}(Empty Clause)"
    return "∨".join(format_literal(lit) for lit in clause)


# --- 3. Main FOL Resolution Algorithm ---
def fol_resolution(kb, negated_query):
    clauses = list(kb) + [negated_query]
    seen = set(clauses)

    print("Initial Clauses (CNF):")
    for idx, c in enumerate(clauses, 1):
        print(f"{idx}. {format_clause(c)}")
    print("-" * 55)

    step = 1
    while True:
        new_clauses = []
        n = len(clauses)
        for i in range(n):
            for j in range(i + 1, n):
                resolvents = resolve(clauses[i], clauses[j])
                for res, subst in resolvents:
                    if res not in seen:
                        sub_str = f"with {subst}" if subst else ""
                        print(f"Step {step}: Resolve [{format_clause(clauses[i])}] & [{format_clause(clauses[j])}] {sub_str}")
                        print(f"--> Derived: {format_clause(res)}\n")
                        step += 1
                        if len(res) == 0:
                            print("Contradiction found! Query is PROVED.")
                            return True
                        seen.add(res)
                        new_clauses.append(res)
        if not new_clauses:
            print("No new clauses derived. Query CANNOT be proved.")
            return False
        clauses.extend(new_clauses)


# --- 4. Case Study Setup (Literal format: (is_negated, Predicate, (Args...))) ---
KB_CNF = [
    ((True, "food", ("x",)), (False, "likes", ("John", "x"))),                                # a. ¬food(x) ∨ likes(John, x)
    ((False, "food", ("Apple",)),),                                                           # b. food(Apple)
    ((False, "food", ("vegetables",)),),                                                      # c. food(vegetables)
    ((True, "eats", ("y", "z")), (False, "killed", ("y",)), (False, "food", ("z",))),         # d. ¬eats(y, z) ∨ killed(y) ∨ food(z)
    ((False, "eats", ("Anil", "Peanuts")),),                                                  # e. eats(Anil, Peanuts)
    ((False, "alive", ("Anil",)),),                                                           # f. alive(Anil)
    ((True, "eats", ("Anil", "w")), (False, "eats", ("Harry", "w"))),                         # g. ¬eats(Anil, w) ∨ eats(Harry, w)
    ((False, "killed", ("g",)), (False, "alive", ("g",))),                                    # h. killed(g) ∨ alive(g)
    ((True, "alive", ("k",)), (True, "killed", ("k",))),                                      # i. ¬alive(k) ∨ ¬killed(k)
]

# Negated Query: ¬likes(John, Peanuts)
NEGATED_QUERY = ((True, "likes", ("John", "Peanuts")),)

# Execute
fol_resolution(KB_CNF, NEGATED_QUERY)


# ============================================================
# Program 10: Alpha-Beta Pruning
# ============================================================

import math


def alpha_beta(node, depth, alpha, beta, is_max, path="Root"):
    # Base case: leaf node (integer value)
    if isinstance(node, int):
        print(f"Leaf [{path}] -> Value: {node}")
        return node, [path]

    if is_max:
        v = -math.inf
        best_path = []
        for i, child in enumerate(node):
            child_name = f"{path}->C{i+1}"
            val, child_path = alpha_beta(child, depth + 1, alpha, beta, False, child_name)
            if val > v:
                v = val
                best_path = [path] + child_path
            alpha = max(alpha, v)
            if alpha >= beta:
                rem = len(node) - (i + 1)
                if rem > 0:
                    print(f"✂ PRUNED at MAX [{path}] (α={alpha} ≥ β={beta}): Skipped {rem} remaining branch(es)")
                break
        return v, best_path
    else:
        v = math.inf
        best_path = []
        for i, child in enumerate(node):
            child_name = f"{path}->C{i+1}"
            val, child_path = alpha_beta(child, depth + 1, alpha, beta, True, child_name)
            if val < v:
                v = val
                best_path = [path] + child_path
            beta = min(beta, v)
            if alpha >= beta:
                rem = len(node) - (i + 1)
                if rem > 0:
                    print(f"✂ PRUNED at MIN [{path}] (α={alpha} ≥ β={beta}): Skipped {rem} remaining branch(es)")
                break
        return v, best_path


# Game Tree from Week-10 Slide 4:
# Root (MAX) -> Left/Right (MIN) -> 4 Subtrees (MAX) -> Leaves: [10,9,14,18,5,4,50,3]
game_tree = [
    [[10, 9], [14, 18]],  # Left MIN subtree
    [[5, 4], [50, 3]]     # Right MIN subtree
]

root_val, optimal_path = alpha_beta(game_tree, 0, -math.inf, math.inf, True)
print("-" * 55)
print(f"Root Node Value: {root_val}")
print(f"Optimal Path: {'->'.join(optimal_path)}")
