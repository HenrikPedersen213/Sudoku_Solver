from abc import ABC, abstractmethod


class Sudoku(ABC):
    """Generic (abstract) representation of Sudoku board"""

    def __init__(self, initial_board: list[list[int]], box_width: int, box_height: int):
        self.initial_board = initial_board
        self.box_width = box_width
        self.box_height = box_height
        self.totalrows = []
        self.totalcolumns = []
        self.totalboxes = []

    def _validate_board_dimensions(self):
        """Validate dimensions of initial board

        Board should be square and compatible with box width and height.
        Raises ValueError if invalid.
        """
        for board in self.initial_board:
            if len(board) != len(self.initial_board):
                raise ValueError("Invalid input: Box width and height must match")
            else:
                pass

        if self.box_height * self.box_width != len(self.initial_board):
            raise ValueError("Invalid input: Box width and height must match")

    def _set_up_board(self):
        """Initialize squares and elements (rows, columns, boxes) of the board"""
        if self.box_height != self.box_width:
            self.initial_board = [
                list(row) for row in zip(*self.initial_board[::-1])
            ]  # method to rotate a box 90 degrees

        naming = 1
        for row in self.initial_board:
            self.totalrows.append(Row(naming))
            self.totalcolumns.append(Column(naming))
            self.totalboxes.append(Box(naming, self.box_width, self.box_height))
            naming += 1

        rowindex = 0
        columindex = 0

        for row in self.initial_board:
            current_row = self.totalrows[rowindex]
            columindex = 0
            for val in row:
                current_column = self.totalcolumns[columindex]
                boxes_per_row = len(self.initial_board) // self.box_width

                boxindex = (rowindex // self.box_height) * boxes_per_row + (
                    columindex // self.box_width
                )
                current_box = self.totalboxes[boxindex]
                temp_val = Square(
                    val,
                    len(self.initial_board),
                    current_row,
                    current_column,
                    current_box,
                )
                current_row.elements.append(temp_val)
                current_column.elements.append(temp_val)
                current_box.elements.append(temp_val)
                columindex += 1
            rowindex += 1

    def _validate_board_values(self):
        """Validate values of board
        - No duplicate values in any row, column, or box.
        - All values are within the valid range.

        Raises ValueError if invalid.
        """
        for squares in (self.totalboxes, self.totalcolumns, self.totalrows):
            for r in squares:
                temp_values = [
                    x.value for x in r.elements if x.value != 0
                ]  # fjerne 0 ere fra lista
                if len(temp_values) != len(set(temp_values)):
                    raise ValueError("Invalid board values")
                else:
                    pass

    # Implement a general solver, or override it in subclasses - your choice
    def solverecursive(self, curr_row, curr_col):
        """General solver tungt inspirert av sudoku
        solving algorithm fra geeksforgeeks,
        bruker backtracking for å løse brettet"""
        board_dimension = self.box_height * self.box_width
        if curr_row == board_dimension - 1 and curr_col == board_dimension:
            return True
        if curr_col == board_dimension:
            return self.solverecursive(curr_row + 1, 0)

        cur_square = self.totalrows[curr_row].elements[curr_col]
        cur_possible = cur_square.possible_values()

        if cur_square.value != 0:
            return self.solverecursive(curr_row, curr_col + 1)

        for num in cur_possible:
            cur_square.value = num
            if self.solverecursive(curr_row, curr_col + 1):
                return True
            cur_square.value = 0
        return False

    def solve(self) -> list[list[int]] | None:
        """Solve Sudoku and return board with all values filled in"""
        solution = []
        if not self.solverecursive(0, 0):
            return None
        for x in self.totalrows:
            temp_list = []
            for i in x.elements:
                temp_list.append(i.value)
            solution.append(temp_list)
            self.initial_board = solution
        return solution

    # Implement a general __str__, or override it in subclasses - your choice
    def __str__(self) -> str:
        """Return string representation of the Sudoku board

        The representation should be "human-readable" and show the boxes, for example:

         . . . | . . . | 7 8 5
         . . 9 | . . 4 | . . .
         3 2 . | . 5 7 | . 9 .
        -------|-------|-------
         . . 2 | . 6 . | . . .
         . . . | . . . | . . 7
         . 5 7 | . 4 2 | 3 . 9
        -------|-------|-------
         4 . . | . . . | 6 2 .
         2 . . | 9 . . | . . .
         . . . | . . . | . . 8
        """
        final_string = "Henriks SUDOKUGAME\n"

        size = len(self.initial_board)

        for row in range(size):
            # horizontal box separator
            if row % self.box_height == 0 and row != 0:
                final_string += (
                    "- " * (size + self.box_width - 1) + "\n"
                )

            for col in range(size):
                # vertical box separator
                if col % self.box_width == 0 and col != 0:
                    final_string += "| "

                value = self.initial_board[row][col]
                final_string += f"{value} "

            final_string += "\n"

        return final_string
# Subclass of Sudoku
class Sudoku_4x4(Sudoku):
    def __init__(self, initial_board, box_width, box_height):
        super().__init__(initial_board, box_width ,box_height)
        self._validate_board_dimensions()
        self._set_up_board()
        self._validate_board_values()


# Subclass of Sudoku
class Sudoku_6x6(Sudoku):
    def __init__(self, initial_board, box_width, box_height):
        super().__init__(initial_board, box_width ,box_height)
        self._validate_board_dimensions()
        self._set_up_board()
        self._validate_board_values()


# Subclass of Sudoku
class Sudoku_9x9(Sudoku):
    def __init__(self, initial_board, box_width, box_height):
        super().__init__(initial_board, box_width ,box_height)
        self._validate_board_dimensions()
        self._set_up_board()
        self._validate_board_values()


class Square:
    """A single square of a Sudoku board"""

    def __init__(
        self, value: int, max_value: int, row: "Row", column: "Column", box: "Box"
    ):
        self.value = value
        self.max_value = max_value
        self.row = row
        self.column = column
        self.box = box
        if value > max_value:
            raise ValueError("Square out of value range")

    def possible_values(self) -> list[int]:
        """Return list of possible values based on values in same row, column, and box"""
        value_list = []
        taken_value = []
        for squares in (self.column, self.row, self.box):
            for value in squares.values():
                taken_value.append(value)
        taken_value = set(taken_value)
        for i in range(1, self.max_value + 1):
            value_list.append(i)
        temp_valuelist = set(value_list)
        return list(temp_valuelist - taken_value)

    def __str__(self):

        return f"{self.value}"


class Element(ABC):
    """Generic Sudoku element containing a collection of squares"""

    def __init__(self):
        self.elements = []

    def add_square(self, square: Square) -> None:
        """ "Adds square to the element list"""
        if square is not None:
            self.elements.append(square)
        elif square in self.elements:
            raise ValueError("Invalid element passed into function call")
        else:
            raise ValueError("Invalid element passed into function call")

    def values(self) -> list[int]:
        """Return values of squares that have been filled in"""
        temp_return = []
        for element in self.elements:
            if element.value != 0:
                temp_return.append(element.value)
        return temp_return  # Placeholder

    @abstractmethod  # This method must be implemented by subclasses
    def __str__(self) -> str:
        """Return string representation of the element"""
        pass


# Subclass of Element
# Should implement __str__ to print as a horizontal row
class Row(Element):
    def __init__(self, rownum):
        super().__init__()
        self.rownum = rownum

    def __str__(self):
        output = f"\n"
        for char in self.elements:
            output += f" {char} "
        return output


# Subclass of Element
# Should implement __str__ to print as a vertical column
class Column(Element):
    def __init__(self, colnum):
        super().__init__()
        self.colnum = colnum

    def __str__(self):
        output = f"Column{self.colnum}: \n"
        for char in self.elements:
            output += f"{char}\n"
        return output


# Subclass of Element
# Should implement __str__ to print as a box
class Box(Element):
    def __init__(self, boxnum, box_width, box_height):
        super().__init__()
        self.boxnum = boxnum
        self.box_width = box_width
        self.box_height = box_height

    def __str__(self):
        output = ""
        for i, char in enumerate(self.elements):
            output += f" {char} "
            if (i + 1) % self.box_width == 0:
                output += "\n"
        return output


board2 = [  # 6x6 board with a simple solution
        [2, 0, 5, 1, 0, 0],
        [0, 3, 4, 2, 5, 6],
        [4, 1, 3, 5, 0, 2],
        [5, 0, 0, 4, 3, 1],
        [0, 0, 2, 0, 1, 4],
        [3, 4, 0, 6, 2, 0],
    ]



