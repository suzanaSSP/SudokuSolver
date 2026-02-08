from squares import Square

class NumberClass:
    def __init__(self, name: int) -> None:
        self.name: int = name
        self.rows = []
        self.rows_temp = []
        self.cols = []
        self.cols_temp = []
        self.squares = []

        self.rows_missing: list[int] = [0,1,2,3,4,5,6,7,8]
        self.cols_missing: list[int] = [0,1,2,3,4,5,6,7,8]
        self.squares_missing: list[Square]= []
    
        self.finished = False

    def initialize_numbers(self, square_list):
        for i in self.rows:
            if i in self.rows_missing:
                self.rows_missing.remove(i)

        for i in self.cols:
            if i in self.cols_missing:
                self.cols_missing.remove(i)

        for s in square_list:
            if self.name in s.numbers_contained:
                self.squares.append(s)
            elif self.name not in s.numbers_contained:
                self.squares_missing.append(s)
                

    
    def refresh_number(self, square:Square, row, col):
        self.squares.append(square)
        self.squares_missing.remove(square)
        self.cols.append(col)
        self.cols_missing.remove(col)
        self.rows.append(row)
        self.rows_missing.append(row)
        
        if row in self.rows_temp:
            self.rows_temp.remove(row)
        if col in self.cols_temp:
            self.cols_temp.remove(col)

        if len(self.cols_missing) == 0 and len(self.rows_missing) == 0:
            self.finished = True



