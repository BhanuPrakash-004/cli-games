import random
import time
import sys
import os

# Check if running on Windows
if os.name == 'nt':
    import msvcrt
else:
    import tty
    import termios

BOARD_WIDTH = 10
BOARD_HEIGHT = 20

# Tetris shapes (I, O, T, S, Z, J, L)
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[0, 1, 0], [1, 1, 1]],  # T
    [[0, 1, 1], [1, 1, 0]],  # S
    [[1, 1, 0], [0, 1, 1]],  # Z
    [[1, 0, 0], [1, 1, 1]],  # J
    [[0, 0, 1], [1, 1, 1]]   # L
]

# ANSI color codes for each piece
PIECE_COLORS = [
    '\033[96m',  # Cyan for I
    '\033[93m',  # Yellow for O
    '\033[95m',  # Magenta for T
    '\033[92m',  # Green for S
    '\033[91m',  # Red for Z
    '\033[94m',  # Blue for J
    '\033[97m'   # White for L
]
RESET_COLOR = '\033[0m'

class Tetris:
    def __init__(self):
        self.board = [[0 for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]
        self.current_piece = None
        self.current_pos = [0, 0]
        self.current_shape_idx = 0
        self.score = 0
        self.game_over = False
        self.spawn_piece()
        
    def spawn_piece(self):
        self.current_shape_idx = random.randint(0, len(SHAPES) - 1)
        self.current_piece = [row[:] for row in SHAPES[self.current_shape_idx]]
        self.current_pos = [0, BOARD_WIDTH // 2 - len(self.current_piece[0]) // 2]
        
        if self.check_collision(self.current_piece, self.current_pos):
            self.game_over = True
    
    def check_collision(self, piece, pos):
        for y, row in enumerate(piece):
            for x, cell in enumerate(row):
                if cell:
                    board_x = pos[1] + x
                    board_y = pos[0] + y
                    
                    if (board_x < 0 or board_x >= BOARD_WIDTH or 
                        board_y >= BOARD_HEIGHT or
                        (board_y >= 0 and self.board[board_y][board_x])):
                        return True
        return False
    
    def merge_piece(self):
        for y, row in enumerate(self.current_piece):
            for x, cell in enumerate(row):
                if cell:
                    board_y = self.current_pos[0] + y
                    board_x = self.current_pos[1] + x
                    if board_y >= 0:
                        self.board[board_y][board_x] = self.current_shape_idx + 1
        
        self.clear_lines()
        self.spawn_piece()
    
    def clear_lines(self):
        lines_cleared = 0
        y = BOARD_HEIGHT - 1
        while y >= 0:
            if all(self.board[y]):
                del self.board[y]
                self.board.insert(0, [0 for _ in range(BOARD_WIDTH)])
                lines_cleared += 1
            else:
                y -= 1
        
        if lines_cleared > 0:
            self.score += lines_cleared * 100
    
    def rotate_piece(self):
        rotated = [[self.current_piece[y][x] 
                   for y in range(len(self.current_piece) - 1, -1, -1)]
                   for x in range(len(self.current_piece[0]))]
        
        if not self.check_collision(rotated, self.current_pos):
            self.current_piece = rotated
    
    def move(self, dx):
        new_pos = [self.current_pos[0], self.current_pos[1] + dx]
        if not self.check_collision(self.current_piece, new_pos):
            self.current_pos = new_pos
    
    def drop(self):
        new_pos = [self.current_pos[0] + 1, self.current_pos[1]]
        if not self.check_collision(self.current_piece, new_pos):
            self.current_pos = new_pos
            return True
        else:
            self.merge_piece()
            return False
    
    def hard_drop(self):
        while self.drop():
            pass
    
    def render(self):
        display = [row[:] for row in self.board]
        
        for y, row in enumerate(self.current_piece):
            for x, cell in enumerate(row):
                if cell:
                    board_y = self.current_pos[0] + y
                    board_x = self.current_pos[1] + x
                    if 0 <= board_y < BOARD_HEIGHT and 0 <= board_x < BOARD_WIDTH:
                        display[board_y][board_x] = self.current_shape_idx + 1
        
        clear_screen()
        print("=" * (BOARD_WIDTH * 2 + 4))
        print(f"  TETRIS - Score: {self.score}")
        print("=" * (BOARD_WIDTH * 2 + 4))
        print()
        
        for row in display:
            print("│ ", end="")
            for cell in row:
                if cell:
                    color = PIECE_COLORS[cell - 1]
                    print(f"{color}█{RESET_COLOR} ", end="")
                else:
                    print("· ", end="")
            print("│")
        
        print("└" + "─" * (BOARD_WIDTH * 2 + 1) + "┘")
        print("\nControls: A/D = Left/Right, W = Rotate, S = Soft Drop, SPACE = Hard Drop, Q = Quit")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key():
    if os.name == 'nt':
        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key == b'\xe0':  # Arrow keys prefix
                key = msvcrt.getch()
                if key == b'K':
                    return 'a'
                elif key == b'M':
                    return 'd'
                elif key == b'H':
                    return 'w'
                elif key == b'P':
                    return 's'
            else:
                return key.decode('utf-8').lower()
        return None
    else:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
            return ch.lower()
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

def play_tetris():
    game = Tetris()
    last_drop = time.time()
    drop_speed = 0.5
    
    game.render()
    
    while not game.game_over:
        current_time = time.time()
        
        if current_time - last_drop > drop_speed:
            game.drop()
            game.render()
            last_drop = current_time
        
        key = get_key()
        
        if key:
            if key == 'a':
                game.move(-1)
                game.render()
            elif key == 'd':
                game.move(1)
                game.render()
            elif key == 'w':
                game.rotate_piece()
                game.render()
            elif key == 's':
                game.drop()
                game.render()
                last_drop = current_time
            elif key == ' ':
                game.hard_drop()
                game.render()
                last_drop = current_time
            elif key == 'q':
                break
        
        time.sleep(0.05)
    
    if game.game_over:
        print(f"\n Game Over! Final Score: {game.score}")
    
    input("\nPress Enter to return to main menu...")

if __name__ == "__main__":
    play_tetris()
