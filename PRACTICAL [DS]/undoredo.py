document = ""

undo_stack = []
redo_stack = []

while True:
    print("\n--- UNDO/REDO SYSTEM ---")
    print("1. Make a Change")
    print("2. Undo Action")
    print("3. Redo Action")
    print("4. Display Document State")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        text = input("Enter text to add: ")

        undo_stack.append(document)
        document += text

        redo_stack.clear()

        print("Change added successfully!")

    elif choice == "2":
        if undo_stack:
            redo_stack.append(document)
            document = undo_stack.pop()

            print("Undo successful!")
        else:
            print("Nothing to undo!")

    elif choice == "3":
        if redo_stack:
            undo_stack.append(document)
            document = redo_stack.pop()

            print("Redo successful!")
        else:
            print("Nothing to redo!")

    elif choice == "4":
        print("Current Document:", document)

    elif choice == "5":
        print("Program exited.")
        break

    else:
        print("Invalid choice! Try again.")