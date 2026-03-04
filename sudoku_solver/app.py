from flask import Flask, render_template, request

app = Flask(__name__)

# Check if valid move
def is_valid(board, row, col, num):
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False

    start_row, start_col = row - row % 3, col - col % 3
    for i in range(3):
        for j in range(3):
            if board[i + start_row][j + start_col] == num:
                return False
    return True

# Backtracking Solver
def solve(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve(board):
                            return True
                        board[row][col] = 0
                return False
    return True


@app.route("/", methods=["GET", "POST"])
def home():
    board = [[0]*9 for _ in range(9)]

    if request.method == "POST":
        for i in range(9):
            for j in range(9):
                value = request.form.get(f"cell-{i}-{j}")
                board[i][j] = int(value) if value else 0

        solve(board)

    return render_template("index.html", board=board)


if __name__ == "__main__":
    app.run(debug=True)