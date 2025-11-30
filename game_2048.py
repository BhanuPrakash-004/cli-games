import random
import os
import sys

if os.name == 'nt':
    import msvcrt
else:
    import tty
    import termios

class Game2048:
    def __init__(self):
        self.board = [[0] * 4 for _ in range(4)]
        self.score = 0
        self.add_new_tile()
        self.add_new_tile()
    
    def add_new_tile(self):
        empty_cells = [(i, j) for i in range(4) for j in range(4) if self.board[i][j] == 0]
        if empty_cells:
            i, j = random.choice(empty_cells)
            self.board[i][j] = 2 if random.random() < 0.9 else 4
    
    def compress(self, row):
        new_row = [i for i in row if i != 0]
        new_row += [0] * (4 - len(new_row))
        return new_row
    
    def merge(self, row):
        for i in range(3):
            if row[i] == row[i + 1] and row[i] != 0:
                row[i] *= 2
                row[i + 1] = 0
                self.score += row[i]
        return row
    
    def move_left(self):
        new_board = []
        changed = False
        for row in self.board:
            new_row = self.compress(row)
            new_row = self.merge(new_row)
            new_row = self.compress(new_row)
            new_board.append(new_row)
            if new_row != row:
                changed = True
        self.board = new_board
        return changed
    
    def move_right(self):
        self.board = [row[::-1] for row in self.board]
        changed = self.move_left()
        self.board = [row[::-1] for row in self.board]
        return changed
    
    def move_up(self):
        self.board = [list(row) for row in zip(*self.board)]
        changed = self.move_left()
        self.board = [list(row) for row in zip(*self.board)]
        return changed
    
    def move_down(self):
        self.board = [list(row) for row in zip(*self.board)]
        changed = self.move_right()
        self.board = [list(row) for row in zip(*self.board)]
        return changed
    
    def can_move(self):
        # Check if any move is possible
        for i in range(4):
            for j in range(4):
                if self.board[i][j] == 0:
                    return True
                if j < 3 and self.board[i][j] == self.board[i][j + 1]:
                    return True
                if i < 3 and self.board[i][j] == self.board[i + 1][j]:
                    return True
        return False
    
    def get_color(self, value):
        colors = {
            0: '\033[90m',      # Dark gray
            2: '\033[97m',      # White
            4: '\033[96m',      # Cyan
            8: '\033[93m',      # Yellow
            16: '\033[92m',     # Green
            32: '\033[94m',     # Blue
            64: '\033[95m',     # Magenta
            128: '\033[91m',    # Red
            256: '\033[93m',    # Yellow
            512: '\033[96m',    # Cyan
            1024: '\033[92m',   # Green
            2048: '\033[91m',   # Red
        }
        return colors.get(value, '\033[97m')
    
    def render(self):
        clear_screen()
        print("=" * 40)
        print(f"  2048 - Score: {self.score}")
        print("=" * 40)
        print()
        
        for row in self.board:
            print("  ", end="")
            for cell in row:
                if cell == 0:
                    print("     ·", end="")
                else:
                    color = self.get_color(cell)
                    print(f" {color}{cell:5}\033[0m", end="")
            print()
            print()
        
        print("\nControls: W/A/S/D or Arrow Keys = Direction, Q = Quit")
        print("Goal: Reach 2048!")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key_blocking():
    if os.name == 'nt':
        key = msvcrt.getch()
        if key == b'\xe0':
            key = msvcrt.getch()
            if key == b'H':
                return 'w'
            elif key == b'P':
                return 's'
            elif key == b'K':
                return 'a'
            elif key == b'M':
                return 'd'
        else:
            return key.decode('utf-8').lower()
    else:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
            return ch.lower()
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

def play_2048():
    game = Game2048()
    game.render()
    
    while game.can_move():
        key = get_key_blocking()
        
        if key == 'q':
            break
        
        changed = False
        if key == 'w':
            changed = game.move_up()
        elif key == 's':
            changed = game.move_down()
        elif key == 'a':
            changed = game.move_left()
        elif key == 'd':
            changed = game.move_right()
        
        if changed:
            game.add_new_tile()
            game.render()
            
            # Check for win
            for row in game.board:
                if 2048 in row:
                    print("\n🎉 Congratulations! You reached 2048!")
                    break
    
    if not game.can_move():
        print(f"\n Game Over! Final Score: {game.score}")
    
    input("\nPress Enter to return to main menu...")

if __name__ == "__main__":
    play_2048()
