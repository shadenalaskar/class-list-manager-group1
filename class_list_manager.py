# Class List Manager - Group 1
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Shaden", "Maryam", "Shahad", "Ghaliah", "Rahaf", "Shaden"]



# Written by: Shaden (task 1)
def count_names(names):
    count = 0
    for name in names:
        count = count + 1
    return count

# Written by: Shahad (task 2)
def search_name(names, name):
    return name in names

# Written by: Ghaliah (task 3)
def sort_names(names):
    sorted_names = sorted (names)
    return sorted_names

# Written by: Rahaf (task 4)
def names_starting_with(names, letter):
    result = []
    for name in names:
        if name.startswith(letter):
            result.append(name)
    return result
    
# Written by: Maryam (task 5)
def remove_duplicates(names):
    unique_names = []
    for name in names:
        if name not in unique_names:
            unique_names.append(name)
    return unique_names
def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Number of names:", count_names(names))
    print("Search for Ghaliah:", search_name(names, "Ghaliah"))
    print("Names in alphabetical order:", sort_names(names))
    print("Names without duplicates:", remove_duplicates(names))
    print("Names starting with S:", names_starting_with(names, "S"))
main()

