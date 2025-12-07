#Jeu Morpion 

EMPTY_CELL = " " 
CROSS = "X" 
CIRCLE = "O"

WINNING_COMBINATIONS = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
] 


def create_board():  
    board = [EMPTY_CELL, EMPTY_CELL, EMPTY_CELL,
             EMPTY_CELL, EMPTY_CELL, EMPTY_CELL,
             EMPTY_CELL, EMPTY_CELL, EMPTY_CELL]
    return board


def display_board(board):
    print()  
    print(" " + board[0] + " | " + board[1] + " | " + board[2] + " ")
    print("---+---+---")
    print(" " + board[3] + " | " + board[4] + " | " + board[5] + " ")
    print("---+---+---")
    print(" " + board[6] + " | " + board[7] + " | " + board[8] + " ")
    print()  


def display_positions_help():
    print("Positions:")  
    print(" 0 | 1 | 2 ")
    print("---+---+---")
    print(" 3 | 4 | 5 ")
    print("---+---+---")
    print(" 6 | 7 | 8 ")
    print()


def check_winner(board, player_sign):
    for combination in WINNING_COMBINATIONS:
        first_position = combination[0]
        second_position = combination[1]
        third_position = combination[2]
        first_cell = board[first_position]
        second_cell = board[second_position]
        third_cell = board[third_position]
        if first_cell == player_sign:
            if second_cell == player_sign:
                if third_cell == player_sign:
                    return True
    return False


def is_board_full(board):
    cell_number = 0
    while cell_number < 9:
        if board[cell_number] == EMPTY_CELL:
            return False
        cell_number = cell_number + 1
    return True


def get_empty_cells(board):
    empty_cells_list = []
    cell_number = 0
    while cell_number < 9:
        if board[cell_number] == EMPTY_CELL:
            empty_cells_list.append(cell_number)
        cell_number = cell_number + 1
    return empty_cells_list


def is_move_valid(board, chosen_position):
    if chosen_position < 0:
        return False
    if chosen_position > 8:  
        return False
    if board[chosen_position] != EMPTY_CELL:
        return False
    return True


def ia(board, signe):
    
    if signe != CROSS and signe != CIRCLE:
        return False
    
    if signe == CROSS:
        opponent_sign = CIRCLE
    else:
        opponent_sign = CROSS

    
    empty_positions = get_empty_cells(board)

    
    if len(empty_positions) == 0:
        return False
    
    for position in empty_positions:
        board[position] = signe

        if check_winner(board, signe) == True:
            board[position] = EMPTY_CELL
            return position
        board[position] = EMPTY_CELL

    
    for position in empty_positions:
        board[position] = opponent_sign
        if check_winner(board, opponent_sign) == True:
            board[position] = EMPTY_CELL
            return position
        board[position] = EMPTY_CELL
    
    
    center_position = 4
    if board[center_position] == EMPTY_CELL:
        return center_position
    
    
    corners_list = [0, 2, 6, 8]
    for corner in corners_list:
        if board[corner] == EMPTY_CELL:
            return corner
    
    first_empty_cell = empty_positions[0]
    return first_empty_cell


def ask_player_move(board, player_sign):
    
    while True:
        message = "Joueur " + player_sign + ", entrez une position (0-8): "
        player_input = input(message)
        
        
        if player_input.isdigit() == True:
            position = int(player_input)
            
            
            if is_move_valid(board, position) == True:
                return position
            else:
                print("Position invalide ou déjà occupée. Réessayez.")
        else:
            print("Veuillez entrer un nombre entre 0 et 8.")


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