from constants import CROSS, CIRCLE
from board import create_board, display_board, display_positions_help, check_winner, is_board_full
from player import ask_player_move, ia

def play_game():
    
    print("========================================")
    print("         JEU DU MORPION")
    print("========================================")

    print()
    print("Modes de jeu:")
    print("1 - Joueur contre Joueur")
    print("2 - Joueur contre IA")
    
    game_mode = 0
    
    while game_mode != 1 and game_mode != 2:
        mode_input = input("Choisissez le mode (1 ou 2): ")
        
        if mode_input.isdigit() == True:
            game_mode = int(mode_input)
            
            if game_mode != 1 and game_mode != 2:
                print("Choix invalide.")
        else:
            print("Veuillez entrer 1 ou 2.")

    board = create_board()
    current_sign = CROSS

    display_positions_help() 
    
    game_is_running = True

    while game_is_running == True:
        display_board(board)
        
        
        if game_mode == 2 and current_sign == CIRCLE:
            
            print("L'IA réfléchit...")
            played_position = ia(board, current_sign)
            
            if played_position is False:
                print("Erreur de l'IA!")
                game_is_running = False
            else:
                print("L'IA joue en position " + str(played_position))
        else:
            
            played_position = ask_player_move(board, current_sign)
        
        
        if game_is_running == True:
            board[played_position] = current_sign

            
            if check_winner(board, current_sign) == True:
                display_board(board)

                if game_mode == 2 and current_sign == CIRCLE:
                    print("L'IA a gagné! Meilleure chance la prochaine fois.")
                else:
                    print("Félicitations! Le joueur " + current_sign + " a gagné!")
                
                game_is_running = False
            
            
            elif is_board_full(board) == True:
                display_board(board)
                print("Match nul!")
                game_is_running = False
            
            
            else:
                if current_sign == CROSS:
                    current_sign = CIRCLE
                else:
                    current_sign = CROSS

    
    print()
    replay_answer = input("Voulez-vous rejouer? (o/n): ")
    
    if replay_answer == "o" or replay_answer == "O":
        play_game()
    else:
        print("Merci d'avoir joué! À bientôt.")


if __name__ == "__main__":
    play_game()