from constants import EMPTY_CELL, WINNING_COMBINATIONS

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
