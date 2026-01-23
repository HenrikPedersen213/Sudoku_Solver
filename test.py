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
        naming = 1
        for row in self.initial_board:
            self.totalrows.append(Row(naming))
            self.totalcolumns.append(Column(naming))
            self.totalboxes.append(Box(naming))
            naming += 1

        rowindex = 0
        columindex = 0

        for row in self.initial_board:
            current_row = self.totalrows[rowindex]
            columindex = 0
            for val in row:
                current_column = self.totalcolumns[columindex]
                boxindex = (rowindex // self.box_height) * self.box_width + (columindex // self.box_width)
                current_box = self.totalboxes[boxindex]
                temp_val = Square(val, len(self.initial_board), current_row, current_column, current_box)
                current_row.elements.append(temp_val)
                current_column.elements.append(temp_val)
                current_box.elements.append(temp_val)
                columindex += 1
            rowindex += 1
        return self.totalboxes, self.totalcolumns, self.totalrows

    def _validate_board_values(self):
        """Validate values of board
        - No duplicate values in any row, column, or box.
        - All values are within the valid range.

        Raises ValueError if invalid.
        """
        pass

    # Implement a general solver, or override it in subclasses - your choice
    def solve(self) -> list[list[int]] | None:
        """Solve Sudoku and return board with all values filled in"""
        pass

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
        final_string = ""
        final_string += "HENRIK'S SUDOKU GAME" + "\n"
        final_string += (
            "* " * (self.box_height * self.box_width + self.box_height)
        )
        for row in self.totalrows:
            final_string += str(row)
        return final_string

# Subclass of Sudoku
class Sudoku_4x4(Sudoku):
    def __init__(self, initial_board, box_width, box_height):
        super().__init__(initial_board, box_width, box_height)
        self._validate_board_dimensions()



# Subclass of Sudoku
class Sudoku_6x6(Sudoku):
    def __init__(self, initial_board, box_width, box_height):
        super().__init__(initial_board, box_width, box_height)
        self._validate_board_dimensions()


# Subclass of Sudoku
class Sudoku_9x9(Sudoku):
    def __init__(self, initial_board, box_width, box_height):
        super().__init__(initial_board, box_width, box_height)
        self._validate_board_dimensions()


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

    def possible_values(self) -> list[int]:
        """Return list of possible values based on values in same row, column, and box"""
        value_list = []
        taken_value = list(set(self.row + self.column + self.box))

        for i in range(self.max_value):
            value_list.append(i)

        temp_valuelist = value_list

        for missing in value_list:
            if missing in taken_value:
                temp_valuelist.remove(missing)
            else:
                pass
        value_list = temp_valuelist
        return value_list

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
    def __init__(self,rownum):
        super().__init__()
        self.rownum = rownum

    def __str__(self):
        output = f'\n'
        for char in self.elements:
            output += f' {char} '
        return output
# Subclass of Element
# Should implement __str__ to print as a vertical column
class Column(Element):
    def __init__(self,colnum):
        super().__init__()
        self.colnum = colnum

    def __str__(self):
        output = f'Column{self.colnum}: \n'
        for char in self.elements:
            output += f'{char}\n'
        return output

# Subclass of Element
# Should implement __str__ to print as a box
class Box(Element):
    def __init__(self, boxnum):
        super().__init__()
        self.boxnum = boxnum
    def __str__(self):
        output = ""
        size = int(len(self.elements) ** 0.5)

        for i, char in enumerate(self.elements):
            output += f" {char} "
            if (i + 1) % size == 0:
                output += "\n"

        return output






board2 = [  # 4x4 board with duplicates
        [2, 0, 0, 1],
        [1, 0, 2, 0],
        [0, 1, 4, 0],
        [1, 2, 1, 0],
    ]

game = Sudoku(board2,2,2)
returned = game._set_up_board()
print(game)

