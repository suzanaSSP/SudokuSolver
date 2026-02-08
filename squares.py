import numpy as np
class Square:
    def __init__(self,  id, numbers_starting: np, rows_indices, cols_indices) -> None:
        self.id = id
        self.square_array: np = numbers_starting
        self.numbers_contained = []
        self.numbers_needed = [1, 2, 3, 4, 5, 6, 7, 8, 9]

        self.rows_indices = rows_indices
        self.cols_indices = cols_indices

        self.finished = False

    def initialize_square(self):
        for x in range(3):
            for y in range(3):
                if self.square_array[x,y] in self.numbers_needed:
                    self.numbers_contained.append(self.square_array[x,y])
                    self.numbers_needed.remove(self.square_array[x,y])

    def refresh_square(self, number):
        self.numbers_contained.append(number.name)
        self.numbers_needed.remove(number.name)

    def print_square(self):
        print(self.square_array)
