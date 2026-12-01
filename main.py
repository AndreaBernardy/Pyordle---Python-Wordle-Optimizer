from game import play_game, computer_game
from player import get_player_guess

def main():
    user_input = ""
    while(user_input != "Exit"):
        user_input = input("Welcome to Pyordle! Type 'Player' to play, or type 'Computer' to test optimal heuristics. Type 'Exit' to exit.")
        if user_input == "Player":
            play_game(get_player_guess, True)
        elif user_input == "Computer":
            computer_game()
        elif user_input == "Exit":
            print("Thank you for using Pyordle!")
        else :
            print("Please enter a valid command!")

if __name__ =="__main__":
    main()


