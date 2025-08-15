# src/number_guesser/utils.py

def validate_input(prompt, type_func, error_message, condition_func=None):
    while True:
        try:
            user_input = input(prompt)
            value = type_func(user_input)
            if condition_func and not condition_func(value):
                print(error_message)
            else:
                return value
        except ValueError:
            print(error_message)


def get_yes_no_input(prompt):
    while True:
        user_input = input(prompt).lower()
        if user_input in ['yes', 'y']:
            return True
        elif user_input in ['no', 'n']:
            return False
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")