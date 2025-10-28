from utils.stages import stages
from utils.game import is_won

def prompt_guess(state: dict) -> str:
    char = input('your guess: ')
    while not char.isalpha() or len(list(char)) > 1 or char in state['wrong letters']:
        print('not valid')
        char = input('your guess: ')   
    return char

def print_status(state: dict) -> None:
    print(stages[state['wrong_guesses']])
    print(state['display'][::-1])
    print('wrong letters: ', end='')
    for let in state['wrong letters']:
        print(let, end=' ')
    print()
        
def print_result(state: dict) -> None:
    if is_won(state):
        print('you saved him\ncongratulations!!!')
    else:
        print(f'loooseeer\nthe word was {state["secret"][::-1]}')