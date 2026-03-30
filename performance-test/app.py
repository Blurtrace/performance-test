from functions.crud import (add_coder,
    show_coders, 
    search_coder, 
    update_coder, 
    delete_product)

from functions.functions import (
    get_numeric_input,
    get_menu_option,
    get_yes_no,
    show_menu
)


def handle_add(coders):

    adding = True

    while adding == True:
        print("\n--- Add Coder ---")
        name    = input("Coder name: ").strip()
        age     = get_numeric_input("Coder age: ")
        course  = input("Course or program: ")
        status  = get_numeric_input("Set a status for the coder: ")
        print(type(status))

        message = add_coder(coders, name, age, course, status)
        print(message)

        answer  = get_yes_no("Add another coder? (y/n): ")
        if answer == "n":
            adding = False

def handle_show(coders):
    show_coders(coders)

def handle_search(coders):
    
    print("\n--- Search Coder ---")
    
    name   = input("Enter the coder's name: ").strip()
    coder = search_coder(coders, name)

    if coder:
        print(f"\nCoder found:")
        print(f"  Name   : {coder["name"]}")
        print(f"  Age    : {coder["age"]}")
        print(f"  Course : {coder["course"]}")
        print(f"  Status : {coder["status"]}")
    else:
        print(f"Coder '{name} not found")

def handle_update(coders):

    print("\n--- Update Coder ---")
    name  = input("Enter the coder to update: ").strip()

    coder = search_coder(coders, name)
    if not coder:
        print(f"Coder '{name}' not found")
        return
    
    print(f"Current name: {coder["name"]} | Current age: {coder["age"]} | Current program : {coder['course']} | Current status : {coder["status"]} ")

    update_age    = get_yes_no("Update age? (y/n): ")
    new_age       = get_numeric_input("New age: ", "int") if update_age == "y" else None

    update_course = get_yes_no("Update program? (y/n): ")
    new_course    = input("New program: ") if update_course == "y" else None

    print("To change status: ")
    print("1. Active")
    print("2. Inactive")
    update_status = get_yes_no("Update status=? (y/n)")
    new_status    = input("Set a new status: ") if update_status == "y" else None
    # status_check  = get_menu_option(new_status, 1,2)

    message       = update_coder(coders, name, new_age, new_course, new_status)
    print(message)

def handle_delete(coders):

    print("\n--- Delete Coder ---")
    name    = input("Enter the coder's name to delete: ").strip()

    confirm = get_yes_no(f"Are you sure you want to delete '{name}'? (y/n): ")

    if confirm == 'y':
        message = delete_product(coders, name)
        print(message)
    else: 
        print("Deletion cancelled")

riwi_coders = {
}

running = False

while running == False:
    show_menu()
    option = get_menu_option(1,8)

    try:
        if option == 1:
            handle_add(riwi_coders)
        
        elif option == 2:
            handle_show(riwi_coders)

        elif option == 3:
            handle_search(riwi_coders)
        
        elif option == 4:
            handle_update(riwi_coders)
        
        elif option == 5:
            handle_delete(riwi_coders)

        elif option == 6:
            print("1")
        
        elif option == 7:
            print("2")
        
        elif option == 8:
            print("Goodbye!")
            running = True

    except Exception as e:
        print(f"Unexcepted error: {e}. Returning to menu")