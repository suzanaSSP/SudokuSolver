from simulator import SudokuSolver

def main():
    ss = SudokuSolver()
    ss.create_squares()
    ss.create_numbers()
    ss.solver()
    # ss.print_finished_sudoku()

main()