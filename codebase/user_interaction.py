'''
This will receive some flags to determine what options to pass to the terminal. It'll validate input
'''

def prompt_user(flag):
    if flag == 'rq': # no search, as filepath is invalid
        input_text = "Options: [R]e-enter filepath, [Q]uit:\n"
    elif flag == 'rsq': # all options
        input_text = "Options: [R]e-enter filepath, [S]earch within folder for git repository, [Q]uit:\n"
    # more flags can be entered later on
    else:
        print("Invalid flag passed to prompt_user() function. Quitting program.")
        quit()
        
    answer = get_user_input(input_text).lower()

    while answer not in ['r','s','q']:
        print("Invalid response, try again.")
        answer = get_user_input(input_text).lower()

    return answer


def get_user_input(text):
    # just checks all user input if it's q for quit
    user_input = input(text)

    if user_input.lower() == 'q':
        print("Quitting program...")
        quit()
    else:
        return user_input