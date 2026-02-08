from squares import Square
from numbers_class import NumberClass
import numpy as np

class SudokuSolver:
    def __init__(self) -> None:
        self.sudoku = np.array([[8,0,0,3,2,0,1,0,0],
                        [0,6,0,8,0,0,0,0,0],
                        [0,0,0,0,0,0,5,0,3],
                        [0,5,0,0,8,0,9,0,1],
                        [9,2,7,0,0,4,0,6,0],
                        [0,0,0,5,6,0,7,4,2],
                        [0,4,0,0,1,2,0,0,0],
                        [3,0,5,0,0,0,0,7,9],
                        [7,8,0,0,0,0,0,0,0]])
        
        self.numbers_class = []
        self.squares_list = []

        self.numbers_finished = 0
    
    def create_squares(self):
        counter = 1

        for row_start in range(0, 9, 3):
            for col_start in range(0, 9, 3):
                array = self.sudoku[row_start:row_start+3, col_start:col_start+3]
                square = Square(counter, array, [row_start, row_start+1, row_start+2],
                                [col_start, col_start+1,col_start+2])
                square.initialize_square()
                self.squares_list.append(square)
                counter += 1

    def create_numbers(self):
        for i in range(1, 10):
            number = NumberClass(i)
            for x in range(9):
                for y in range(9):
                    if self.sudoku[x,y] == i:
                        number.rows.append(x)
                        number.cols.append(y)

            number.initialize_numbers(self.squares_list)
            self.numbers_class.append(number)

    def solver(self):
        added = False
        while self.numbers_finished != 9:
            for number in self.numbers_class:
                if not number.finished:
                    for square in number.squares_missing:
                        if not square.finished:
                            while not added:
                                added = self.loop_over_square(square, number)
                elif number.finished:
                    self.numbers_finished+=1
                    self.numbers_class.remove(number)

        print("finished :D")

    def loop_over_square(self, square: Square, number: NumberClass):
        added = False
        counter = 0
        temp_row = 0
        temp_col = 0

        for row in square.rows_indices:
            if row in number.rows_missing:
                for col in square.cols_indices:
                    if col in number.cols_missing:
                        if self.sudoku[row, col] == 0:
                            counter += 1
                            temp_row = row
                            temp_col = col
                            if len(square.numbers_needed) == 1:
                                self.add_last_item(square, number)

        if counter == 1:
            square.refresh_square(number)
            number.refresh_number(square, temp_row, temp_col)
            self.sudoku[temp_row, temp_col] = number.name
            added = True

            print("Added", number.name, "at [", temp_row, temp_col, square.id, "]")

        return added

    def add_last_item(self, square, number):
        for r in square.rows_indices:
            for c in square.cols_indices:
                if self.sudoku[r,c] == 0:
                    self.sudoku[r,c] = number.name
                    if len(square.numbers_needed) == 0:
                        square.finished = True


    def print_finished_sudoku(self):
        print(self.sudoku)


                    




