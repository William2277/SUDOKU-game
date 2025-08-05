from sudoku import Sudoku

def main():
    print("Welcome to Sudoku!")
    difficulty = int(input("Enter difficulty level (3-6): "))
    game = Sudoku(difficulty)
    
    while True:
        game.print_board()
        user_input = input("Enter move (row, col, num) or 'exit' to quit or 'solve' to see solution: ")
        
        if user_input.lower() == 'exit':
            print("Thanks for playing!")
            break

        if user_input.lower() == 'solve':
            print("Solution:")
            game.solve()
            game.print_board()
            break
        
        try:
            row, col, num = map(int, user_input.split(','))
            row -= 1  # Adjust for 0-indexing
            col -= 1
            if game.make_move(row, col, num):
                print("Move accepted.")
            else:
                print("Invalid move. Try again.")
        except ValueError:
            print("Invalid input format. Please enter as 'row,col,num'.")
        except Exception as error:
            print(f"An error occurred: {error}")

main()

