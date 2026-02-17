'''
Ariya Tikoo
No lab partners
'''

def create_game_state(size, token_max):
    """Returns a list of the number of tokens per row, with size setting the length of the list and token_max controlling the values."""
    num_tokens_per_row = []
    i = 1

    while i <= size:
        if i < token_max:
            num_tokens_per_row.append(i)
        else:
            num_tokens_per_row.append(token_max)
        i += 1

    return num_tokens_per_row

def is_valid_move(game_state, row, takes):
    """Validates user's raw input for row selection and token removal."""

    if not row.isdigit() or not takes.isdigit():
        return False

    row_int = int(row)
    takes_int = int(takes)
    
    if row_int < 1 or row_int > len(game_state):
        return False
    
    if takes_int < 1 or takes_int > 3:
        return False

    if takes_int > game_state[row_int - 1]:
        return False

    return True

def update(game_state, row, takes):
    """Returns a newly created list that represents the board after the provided number of tokens have been taken from the provided row. """
    new_state = list(game_state) 
    new_state[row] = new_state[row] - takes
    return new_state

def draw_game_state(game_state):
    """Prints a visual representation of the game board. """
    print("=" *20)

    for index, value in enumerate(game_state, start=1):
        line = str(index) + " " + ("#" * value)
        print(line)

    print("=" *20)

def is_over(game_state):
    """Returns a boolean to determine whether or not the game is over. """
    for value in game_state:
        if value != 0:
            return False
    return True


if __name__ == "__main__":
    assert create_game_state(5, 3) == [1,2,3,3,3]
    assert create_game_state(0, 3) == []
    assert create_game_state(2, 3) == [1, 2]
    assert update([5,3,4,1], 2, 3) == [5,3,1,1]
    draw_game_state([5,2,3,1])
    print("Passed all tests.")
