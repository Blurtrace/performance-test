def add_coder(riwi_coders,name, age, course, status):

    if name.lower() in [k.lower() for k in riwi_coders.keys()]:
        return (f"Coder '{name}', already exists. Use update to modify it")
        
    riwi_coders[name] = {"age" : age,
                    "course" : course, 
                    "status" : status}
                    

    print(add_coder(riwi_coders, "Juan", 25, "Backend", "Active"))
    return (f"Coder '{name}' added succesfully")


def show_coders(coders):

    if len(coders) == 0:
        print("There are no coders yet")
        return
    
    print("\n--- Coders---")
    print(f"{'#':<} {'name':<20} {'age':>10} {'course':>10} {'status':>12}")
    print("-" * 58)

    for i, coder in enumerate(coders, 1):
        print(
            f"{i:<4} {coder['name']:<20}"
            f"{coder['age']:>9}"
            f"{coder['course']:>10}"
            f"{coder['status']:>11}"
        )

    print("-" * 58)


def search_coder(coders, name):

    for coder in coders:
        if coder["name"].lower() == name.lower():
            return coder
        
def update_coder(coders, name, new_name = None, new_age = None, new_course = None, new_status = None):

    coder = search_coder(coders, name)

    if coder is None:
        return f"Product '{name}' not found"
    
    if new_name is not None:
        coder["name"] = new_name

    if new_age is not None:
        coder["age"] = new_age
    
    if new_course is not None:
        coder["course"] = new_course
    
    if new_status is not None:
        coder["status"] = new_status
    
    return f"Coder '{name}' updated succesfully"

def delete_product(coders, name):
    coder = search_coder(coders, name)

    if coder is None:
        return f"Coder '{name}' not found"

    coders.remove(coder)
    return f"Coder '{name}' deleted succesfully"

