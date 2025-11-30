import os
import sys

if os.name == 'nt':
    import msvcrt
else:
    import tty
    import termios

class TicTacToe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.winner = None
        self.game_over = False
    
    def make_move(self, row, col):
        if self.board[row][col] == ' ':
            self.board[row][col] = self.current_player
            return True
        return False
    
    def check_winner(self):
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] != ' ':
                self.winner = row[0]
                self.game_over = True
                return
        
        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != ' ':
                self.winner = self.board[0][col]
                self.game_over = True
                return
        
        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != ' ':
            self.winner = self.board[0][0]
            self.game_over = True
            return
        
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != ' ':
            self.winner = self.board[0][2]
            self.game_over = True
            return
        
        # Check for draw
        if all(self.board[i][j] != ' ' for i in range(3) for j in range(3)):
            self.game_over = True
            self.winner = 'Draw'
    
    def switch_player(self):
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
    def render(self):
        clear_screen()
        print("=" * 40)
        print("  TIC-TAC-TOE")
        print("=" * 40)
        print()
        
        print("     1   2   3")
        print("   ┌───┬───┬───┐")
        for i, row in enumerate(self.board):
            print(f" {i+1} │", end="")
            for j, cell in enumerate(row):
                if cell == 'X':
                    print(f" \033[96m{cell}\033[0m ", end="")
                elif cell == 'O':
                    print(f" \033[91m{cell}\033[0m ", end="")
                else:
                    print(f" {cell} ", end="")
                if j < 2:
                    print("│", end="")
            print("│")
            if i < 2:
                print("   ├───┼───┼───┤")
        print("   └───┴───┴───┘")
        print()
        
        if not self.game_over:
            print(f"Current Player: \033[96m{self.current_player}\033[0m" if self.current_player == 'X' 
                  else f"Current Player: \033[91m{self.current_player}\033[0m")
            print("\nEnter position (row col), e.g., '1 2' or 'Q' to quit")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def play_tictactoe():
    game = TicTacToe()
    game.render()
    
    while not game.game_over:
        try:
            move = input("\nYour move: ").strip().upper()
            
            if move == 'Q':
                break
            
            parts = move.split()
            if len(parts) != 2:
                print("Invalid input! Use format: row col (e.g., 1 2)")
                input("Press Enter to continue...")
                game.render()
                continue
            
            row = int(parts[0]) - 1
            col = int(parts[1]) - 1
            
            if row < 0 or row > 2 or col < 0 or col > 2:
                print("Invalid position! Use numbers 1-3")
                input("Press Enter to continue...")
                game.render()
                continue
            
            if game.make_move(row, col):
                game.check_winner()
                if not game.game_over:
                    game.switch_player()
                game.render()
            else:
                print("That position is already taken!")
                input("Press Enter to continue...")
                game.render()
        
        except (ValueError, IndexError):
            print("Invalid input! Use format: row col (e.g., 1 2)")
            input("Press Enter to continue...")
            game.render()
    
    if game.game_over:
        if game.winner == 'Draw':
            print("\n🤝 It's a Draw!")
        else:
            color = '\033[96m' if game.winner == 'X' else '\033[91m'
            print(f"\n🎉 Player {color}{game.winner}\033[0m wins!")
    
    input("\nPress Enter to return to main menu...")

if __name__ == "__main__":
    play_tictactoe()
