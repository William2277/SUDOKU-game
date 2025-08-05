import random


class Sudoku:

    def __init__(self, difficulty = 4):

        self.board = self.generate_board(difficulty)
        # self.rows = [row for row in self.board]
        # self.cols = [list(col) for col in zip(*self.board)]
        # self.boxes = [[self.board[i][j] for i in range(box_row_start, box_row_start + 3)
        #                for j in range(box_col_start, box_col_start + 3)]
        #               for box_row_start in (0, 3, 6) for box_col_start in (0, 3, 6)]


    def generate_board(self, difficulty):
        # Logic to generate a new Sudoku puzzle
        self.board = [[0, 0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 0, 0]]

        self.solve()  # fill a valid board
        self.remove_random_numbers(difficulty)
        return self.board

        
    def find_empty(self):
        # Find an empty cell in the Sudoku board
        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:
                    return (row, col)


    def remove_random_numbers(self, difficulty):
        # remove random numbers from board based on difficulty
        num_to_remove = difficulty * 10  # Example logic for difficulty
        while num_to_remove > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            if self.board[row][col] != 0:
                self.board[row][col] = 0
                num_to_remove -= 1


    def is_valid_move(self, row, col, num):

        # check that number is not being overwritten
        if self.board[row][col] != 0:
            return False
        
        # Check if the number is not in the current row and column
        if num in self.board[row] or num in [self.board[i][col] for i in range(9)]:
            return False

        # Check the 3x3 box
        box_row_start = (row // 3) * 3
        box_col_start = (col // 3) * 3
        for i in range(box_row_start, box_row_start + 3):
            for j in range(box_col_start, box_col_start + 3):
                if self.board[i][j] == num:
                    return False

        return True
    

    def make_move(self, row, col, num):
        # Make a move if it's valid
        if self.is_valid_move(row, col, num):
            self.board[row][col] = num
            return True
        return False


    def solve(self):
        # Logic to solve the Sudoku puzzle
        empty = self.find_empty()
        if not empty:
            return True  # Board is solved

        row, col = empty
        nums = list(range(1, 10))
        random.shuffle(nums)

        for num in nums:
            if self.is_valid_move(row, col, num):
                self.board[row][col] = num
                if self.solve():
                    return True
                self.board[row][col] = 0  # backtrack

        return False
    

    def print_board(self):
        # Logic to print the Sudoku board
        print("  +-------+-------+-------+")
        for i, row in enumerate(self.board):
            print("  |", end=" ")
            for j, num in enumerate(row):
                char = str(num) if num != 0 else "."
                print(char, end=" ")
                if (j + 1) % 3 == 0:
                    print("|", end=" ")
            print()
            if (i + 1) % 3 == 0:
                print("  +-------+-------+-------+")