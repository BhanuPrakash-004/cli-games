import os
import sys

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_menu():
    clear_screen()
    print("=" * 50)
    print("         CLI GAMES - MAIN MENU")
    print("=" * 50)
    print("\n Available Games:\n")
    print("  1. Tetris")
    print("  2. Snake")
    print("  3. 2048")
    print("  4. Tic-Tac-Toe")
    print("  5. Exit")
    print("\n" + "=" * 50)

def main():
    while True:
        show_menu()
        choice = input("\nSelect a game (1-5): ").strip()
        
        if choice == '1':
            from tetris import play_tetris
            play_tetris()
        elif choice == '2':
            from snake import play_snake
            play_snake()
        elif choice == '3':
            from game_2048 import play_2048
            play_2048()
        elif choice == '4':
            from tictactoe import play_tictactoe
            play_tictactoe()
        elif choice == '5':
            clear_screen()
            print("Thanks for playing! Goodbye!")
            sys.exit(0)
        else:
            input("\nInvalid choice! Press Enter to continue...")

if __name__ == "__main__":
    main()
