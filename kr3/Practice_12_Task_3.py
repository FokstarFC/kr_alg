# Практическая работа № 12. Задание 3
# Алгоритм минимакс для игры «Крестики-нолики»

class GameNode:
    def __init__(self, name, value=None, children=None):
        self.name = name
        self.value = value
        self.children = children or []


def minimax(node, maximizing):
    # Рекурсивный минимакс для произвольного дерева игры
    if not node.children:
        return node.value, [node.name]

    if maximizing:
        best_val = -float('inf')
        best_path = []
        for child in node.children:
            val, path = minimax(child, False)
            if val > best_val:
                best_val = val
                best_path = [node.name] + path
        return best_val, best_path
    else:
        best_val = float('inf')
        best_path = []
        for child in node.children:
            val, path = minimax(child, True)
            if val < best_val:
                best_val = val
                best_path = [node.name] + path
        return best_val, best_path


# 1. Дерево игры из задания 3 (MAX = X, MIN = O)
# Оценки: 1 = победа X, -1 = победа O, 0 = ничья
# Ветвь 1 (O1): [1, 0, 0]
# Ветвь 2 (O2): [-1, 1]
# Ветвь 3 (O3): [0, -1]
# Ветвь 4 (O4): [0, 1]
o1 = GameNode("O1 (ветвь 1)", children=[
    GameNode("Лист 1.1 (+1: победа X)", value=1),
    GameNode("Лист 1.2 (0: ничья)", value=0),
    GameNode("Лист 1.3 (0: ничья)", value=0),
])
o2 = GameNode("O2 (ветвь 2)", children=[
    GameNode("Лист 2.1 (-1: победа O)", value=-1),
    GameNode("Лист 2.2 (+1: победа X)", value=1),
])
o3 = GameNode("O3 (ветвь 3)", children=[
    GameNode("Лист 3.1 (0: ничья)", value=0),
    GameNode("Лист 3.2 (-1: победа O)", value=-1),
])
o4 = GameNode("O4 (ветвь 4)", children=[
    GameNode("Лист 4.1 (0: ничья)", value=0),
    GameNode("Лист 4.2 (+1: победа X)", value=1),
])
root = GameNode("X (корень)", children=[o1, o2, o3, o4])

print("=== 1. АНАЛИЗ ДЕРЕВА ИГРЫ ИЗ ЗАДАНИЯ 3 ===")
branch_results = []
for child in root.children:
    val, path = minimax(child, maximizing=False)
    branch_results.append((child.name, val, path))
    print(f"  {child.name}: оценка MIN(O) = {val:+d} | оптимальный ответ O: {' -> '.join(path)}")

root_val, opt_path = minimax(root, maximizing=True)
opt_branches = [name for name, v, _ in branch_results if v == root_val]

outcome_text = {1: "победа X", 0: "ничья", -1: "победа O"}[root_val]
print(f"\nЗначение корня MAX(X): {root_val} ({outcome_text})")
print(f"Оптимальные ходы для X: {', '.join(opt_branches)}")
print(f"Пример оптимальной последовательности ходов: {' -> '.join(opt_path)}")

# 2. Проверка на полном поле крестиков-ноликов 3x3 (с мемоизацией)
print("\n=== 2. ПРОВЕРКА НА ПОЛНОЙ ДОСКЕ КРЕСТИКОВ-НОЛИКОВ 3x3 ===")
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


def check_winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != '.' and board[a] == board[b] == board[c]:
            return 1 if board[a] == 'X' else -1
    if '.' not in board:
        return 0
    return None


memo = {}


def minimax_ttt(board, is_x_turn):
    key = (board, is_x_turn)
    if key in memo:
        return memo[key]
    res = check_winner(board)
    if res is not None:
        return res, None

    best_move = None
    if is_x_turn:
        best_val = -2
        for i, cell in enumerate(board):
            if cell == '.':
                nxt = board[:i] + 'X' + board[i + 1:]
                val, _ = minimax_ttt(nxt, False)
                if val > best_val:
                    best_val = val
                    best_move = i
    else:
        best_val = 2
        for i, cell in enumerate(board):
            if cell == '.':
                nxt = board[:i] + 'O' + board[i + 1:]
                val, _ = minimax_ttt(nxt, True)
                if val < best_val:
                    best_val = val
                    best_move = i
    memo[key] = (best_val, best_move)
    return best_val, best_move


empty_board = '.' * 9
full_val, first_move = minimax_ttt(empty_board, True)
print(f"Оценка пустой доски 3x3 при оптимальной игре обоих игроков: {full_val} (ничья)")
print(f"Просчитано уникальных состояний: {len(memo)}")

# Симуляция одной оптимальной партии на доске 3x3
board = empty_board
turn_x = True
moves_log = []
while check_winner(board) is None:
    _, mv = minimax_ttt(board, turn_x)
    sym = 'X' if turn_x else 'O'
    board = board[:mv] + sym + board[mv + 1:]
    moves_log.append(f"{sym}->клетка {mv + 1}")
    turn_x = not turn_x

print("Оптимальная партия (клетки 1..9): " + " -> ".join(moves_log))
print(f"Итог партии на доске 3x3: {check_winner(board)} (ничья)")
