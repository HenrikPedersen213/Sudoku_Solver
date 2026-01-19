from abc import ABC, abstractmethod

board = [  # 6x6 board with a simple solution
        [2, 0, 5, 1, 0, 0],
        [0, 3, 4, 2, 5, 6],
        [4, 1, 3, 5, 0, 2],
        [5, 0, 0, 4, 3, 1],
        [0, 0, 2, 0, 1, 4],
        [3, 4, 0, 6, 2, 0],
    ]



class Sudoku(ABC):
    """Generic (abstract) representation of Sudoku board"""

    def __init__(self, initial_board: list[list[int]], box_width: int, box_height: int):
        self.intitial_board = initial_board
        self.box_width = box_width
        self.box_height = box_height

self = Sudoku(board,3,2)

final_string = ""
final_string += "HENRIK'S SUDOKU self" + "\n"
final_string += ("* " * (self.box_height*self.box_width + self.box_height)+ "\n")
for row in range(len(board)):
    if row % self.box_width == 0 and row != 0:
        final_string += ("- " * (self.box_height*self.box_width + self.box_height) + "\n")

    for col in range(len(board[0])):
        if col % self.box_height == 0 and col != 0:
            final_string += (" | ")

        if col == (self.box_height*self.box_width) - 1:
            final_string += (str(board[row][col]) + "\n")
        else:
            final_string += (str(board[row][col]) + " ")
final_string += ("\n")
print(final_string)


