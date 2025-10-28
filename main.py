from utils.words import choose_secret_word
from utils.game import *
from utils.io import *

if __name__ == '__main__':
    secret_word = choose_secret_word()
    dict_state = init_state(secret_word)
    while dict_state['wrong_guesses'] < dict_state['max_tries'] or not is_won():
        char = prompt_guess()
        apply_guess(dict_state, char)
        print_status(dict_state)
    print_result