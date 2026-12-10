dictionary = {
    "needle": "a small, slender, pointed implement used for sewing",
    "thread": "a long, thin strand of cotton, nylon, or other fibers used in sewing",
    "scissors": "a tool used for cutting paper, cloth, and other materials",
    "pin": "a small, slender piece of metal used for fastening or securing things together",
    "tape": "a narrow strip of material used for sticking things together",
    "measuring tape": "a flexible ruler used to measure size or distance",
    "seam ripper": "a small tool used for removing stitches",
    "thimble": "a small protective cap worn on the finger while sewing"
}
print("This dicitonary allows you to add, remove, and view definitions.")
print("1: Add a definition")
print("2: Remove a definition")
print("3: Search for a specific definition")
print("4: Exit")
end = False
while not end:
    choice = input("What do you want to do? ")

    if choice == "1":
        word = input("Enter the word you want to define: ")
        definition = input("Enter the definition: ")
        dictionary[word] = definition
        print(f"Definition for '{word}' added successfully.")
        continue
    elif choice == "2":
        wordToRemove = input("Enter the word you want to remove: ")
        for word in dictionary:
            if word == wordToRemove:
                del dictionary[word]
                print(f"Definition for '{wordToRemove}' removed successfully.")
                continue
        else:
            print(f"No definition found for '{wordToRemove}'.")
            continue
    elif choice == "3":
        wordToSearch = input("Enter the word you want to search for: ")
        if wordToSearch in dictionary:
            print(f"Definition for '{wordToSearch}': {dictionary[wordToSearch]}")
            continue
        else:
            print(f"No definition found for '{wordToSearch}'.")
            continue
    elif choice == "4":
        print("Exiting the program.")
        end = True
    else:
        print("Invalid choice. Please select a valid option.")


