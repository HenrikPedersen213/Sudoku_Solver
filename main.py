from pathlib import Path
from sudoku_reader import read_sudoku_boards
from sudoku import Sudoku

boards = read_sudoku_boards(Path("sudoku_datafiler/9x9_easy.txt"))

for board,solution in boards:
    sudoku = Sudoku(board, 3,3)
    sudoku._validate_board_dimensions()
    sudoku._set_up_board()
    sudoku._validate_board_values
    solved = sudoku.solve()
    assert solved == solution
print("passed")
