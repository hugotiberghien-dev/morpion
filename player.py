from constants import CROSS, CIRCLE, EMPTY_CELL
from board import is_move_valid, get_empty_cells, check_winner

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
