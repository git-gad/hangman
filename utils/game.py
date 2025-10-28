# from utils.words import choose_secret_word
# from utils.stages import stages

# secret_word = choose_secret_word()

def init_state(secret: str, max_tries: int = 10) -> dict:
    display = encrypt(secret)
    guessed = set()
    dict_state = {'secret': secret, 'display': display,
                  'guessed': guessed, 'wrong_guesses': 0,
                  'max_tries': max_tries, 'wrong letters': []}
    return dict_state
    
def encrypt(secret_word):
    result = ''
    for letter in secret_word:
        result += '_ '
    return result
    
def validate_guess(ch: str, guessed: set[str], dict_state: dict) -> tuple[bool, str]:
    return (True, ch, dict_state) if ch in dict_state['secret'] else (False, ch, dict_state)

def	apply_guess(state: dict, ch: str) -> bool:
    if ch in state['secret']:
        state['guessed'].add(ch)
        render_display(state, ch)
        return True
    else:
        state['wrong_guesses'] += 1
        state['wrong letters'].append(ch)
        return False
    
def render_display(state: dict, ch: str):
    count = state['secret'].count(ch)
    start = 0
    for _ in range(count):
        index = state['secret'].index(ch, start)
        new_display = list(state['display'])
        new_display[index * 2] = ch
        state['display'] = ''.join(new_display)
        start = index + 1
        
def is_won(state: dict):
    return True if '_' not in state['display'] else False



# dict_state = init_state(secret_word)

# while dict_state['wrong_guesses'] < dict_state['max_tries']:
#     char = input('your guess ')
#     while not char.isalpha() or char in dict_state['wrong letters'] or char in dict_state['guessed']:
#         print('not valid')
#         char = input('your guess ')
#     apply_guess(dict_state, char)
#     print(stages[dict_state['wrong_guesses']])
#     print(dict_state['display'][::-1])
#     # print(dict_state)
#     for char in dict_state['wrong letters']:
#         print(char, end=' ')
#     if is_won(dict_state):
#         print('you saved him\ncongratulations!!!')
#         break
# print('looseer')
# print(f'the word was {dict_state["secret"]}')
    
# print(apply_guess(dict_state, 'י'))

# print(validate_guess('י', dict_state['guessed'], dict_state))

# print(encrypt(secret_word))

    
    


    
#      {
#   "secret": str,                 # המילה הסודית
#   "display": list[str],          # רשימת תווים לתצוגה, "_"
#   "guessed": set[str],           # אותיות שנוחשו
#   "wrong_guesses": int,          # כמה טעויות בוצעו
#   "max_tries": int               # מגבלה
# }

