"""
Ariya Tikoo
CSCI 1913 Project 1
"""

def generate_board(an_int):
    """Create a game board with an alternating pattern in each row. """

    row_one = [(1 if i % 2 == 0 else 2) for i in range(an_int)]
    row_two = [(2 if i % 2 == 0 else 1) for i in range(an_int)]

    board = [(row_one if i % 2 == 0 else row_two) for i in range(an_int)]

    for row in board:
        print(row)
    
    return board

def get_board_as_string(board):
    """Returns board created in string form.  """
    if not board:
        return ""

    size = len(board)

    white = "\u25CB"
    black = "\u25CF"

    header = "   " + " ".join(str(ind % 10) for ind in range(size)) + "\n"
    board_str = header
    
    row_separator = "  +"
    for i in range(size):
        row_separator = row_separator + "-+"
    row_separator += "\n"

    board_str += row_separator
    for r in range(size):
        row = str(r % 10) + " |"
        for c in range(size):
            cell = board[r][c]
            if cell == 1:
                token = black
            if cell == 2:
                token = white
            row += token + "|"
        board_str += row + "\n" + row_separator 

    return board_str



if __name__ == "__main__":
    generate_board(6)
    generate_board(8)
    generate_board(11)

    print(get_board_as_string(generate_board(8)))
    print(get_board_as_string(generate_board(15)))

       