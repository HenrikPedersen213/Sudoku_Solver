from pathlib import Path
from sudoku_reader import read_single_sudoku_board
from sudoku import Sudoku

board = read_single_sudoku_board(
    Path("sudoku_datafiler/bonusoppgaver/100x100.txt")
)

sudoku = Sudoku(board, 10, 10)
sudoku._validate_board_dimensions()
sudoku._set_up_board()
sudoku._validate_board_values()
solved = sudoku.solve()

print(sudoku)
