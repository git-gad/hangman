from utils.words import choose_secret_word
from utils.game import *
from utils.io import *
from utils.stages import stages

if __name__ == '__main__':
    secret_word = choose_secret_word()
    dict_state = init_state(secret_word)
    while dict_state['wrong_guesses'] < dict_state['max_tries'] and not is_won(dict_state):
        char = prompt_guess(dict_state)
        apply_guess(dict_state, char)
        print(dict_state)
        print_status(dict_state)
    print_result(dict_state)