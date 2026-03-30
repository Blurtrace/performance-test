def get_numeric_input(message):
    number_validator = False

    while number_validator == False:
        value = input(message).strip()

        try:
            number = int(value)
            if number < 0 or "":
                print("Enter a non-negative number")
                continue
        
            number_validator = True
        
        except ValueError:
            print("Enter only numbers")
        
        return number

def get_menu_option(min_option, max_option):

    option_validator = False

    while option_validator == False:
        
        value = input("Select an option: ").strip()

        try:
            option = int(value)

            if option < min_option or option > max_option:
                print(f"Enter a valid option ({min_option} - {max_option})")
                continue
            option_validator = True

        except ValueError:
            print("Enter only numbers")
    
    return option

def get_yes_no(message):

    answer_validator = False

    while answer_validator == False:
        value = input(message).strip().lower()

        if value == "y" or value == "n":
            answer_validator = True
        else:
            print("Print only 'y' or 'n' ")

    return value

def show_menu():

    print("\n========== Inventory Manager ==========")
    print("1. Add a new coder")
    print("2. Show coders")
    print("3. Search a coder")
    print("4. Update coder information")
    print("5. Delete a coder")
    print("6. Save CSv")
    print("7. Load CSv")
    print("8. Exit")

