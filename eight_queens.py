N = 8
solutions = []

def is_safe(board, row, col):
    for i in range(col):
        if board[row][i] == 1:
            return False
        for j in range(N):
            if board[j][i] == 1 and abs(j - row) == abs(i - col):
                return False
    return True

def solve(board, col):
    if col == N:
        solution = []
        for i in range(N):
            for j in range(N):
                if board[i][j] == 1:
                    solution.append(i + 1)
        solutions.append(solution)
        return

    for i in range(N):
        if is_safe(board, i, col):
            board[i][col] = 1
            solve(board, col + 1)
            board[i][col] = 0

board = [[0]*N for _ in range(N)]
solve(board, 0)

print("Total Solutions:", len(solutions))
for i, sol in enumerate(solutions, 1):
    print(f"Solution {i}: {sol}")
