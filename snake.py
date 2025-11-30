import random
import time
import sys
import os

if os.name == 'nt':
    import msvcrt
else:
    import tty
    import termios

BOARD_WIDTH = 20
BOARD_HEIGHT = 15

class Snake:
    def __init__(self):
        self.snake = [[BOARD_HEIGHT // 2, BOARD_WIDTH // 2]]
        self.direction = [0, 1]  # Start moving right
        self.food = self.spawn_food()
        self.score = 0
        self.game_over = False
        
    def spawn_food(self):
        while True:
            food = [random.randint(0, BOARD_HEIGHT - 1), random.randint(0, BOARD_WIDTH - 1)]
            if food not in self.snake:
                return food
    
    def move(self):
        head = [self.snake[0][0] + self.direction[0], self.snake[0][1] + self.direction[1]]
        
        # Check collision with walls
        if (head[0] < 0 or head[0] >= BOARD_HEIGHT or 
            head[1] < 0 or head[1] >= BOARD_WIDTH):
            self.game_over = True
            return
        
        # Check collision with self
        if head in self.snake:
            self.game_over = True
            return
        
        self.snake.insert(0, head)
        
        # Check if food eaten
        if head == self.food:
            self.score += 10
            self.food = self.spawn_food()
        else:
            self.snake.pop()
    
    def change_direction(self, new_direction):
        # Prevent reversing
        if [new_direction[0] + self.direction[0], new_direction[1] + self.direction[1]] != [0, 0]:
            self.direction = new_direction
    
    def render(self):
        clear_screen()
        print("=" * (BOARD_WIDTH * 2 + 4))
        print(f"  SNAKE - Score: {self.score}")
        print("=" * (BOARD_WIDTH * 2 + 4))
        print()
        
        for i in range(BOARD_HEIGHT):
            print("│ ", end="")
            for j in range(BOARD_WIDTH):
                if [i, j] == self.snake[0]:
                    print("\033[92m●\033[0m ", end="")  # Head in green
                elif [i, j] in self.snake:
                    print("\033[92m○\033[0m ", end="")  # Body in green
                elif [i, j] == self.food:
                    print("\033[91m★\033[0m ", end="")  # Food in red
                else:
                    print("· ", end="")
            print("│")
        
        print("└" + "─" * (BOARD_WIDTH * 2 + 1) + "┘")
        print("\nControls: W/A/S/D or Arrow Keys = Direction, Q = Quit")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key():
    if os.name == 'nt':
        if msvcrt.kbhit():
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

def play_snake():
    game = Snake()
    last_move = time.time()
    move_speed = 0.15
    
    game.render()
    
    while not game.game_over:
        current_time = time.time()
        
        key = get_key()
        if key:
            if key == 'w':
                game.change_direction([-1, 0])
            elif key == 's':
                game.change_direction([1, 0])
            elif key == 'a':
                game.change_direction([0, -1])
            elif key == 'd':
                game.change_direction([0, 1])
            elif key == 'q':
                break
        
        if current_time - last_move > move_speed:
            game.move()
            game.render()
            last_move = current_time
        
        time.sleep(0.01)
    
    if game.game_over:
        print(f"\n Game Over! Final Score: {game.score}")
    
    input("\nPress Enter to return to main menu...")

if __name__ == "__main__":
    play_snake()
