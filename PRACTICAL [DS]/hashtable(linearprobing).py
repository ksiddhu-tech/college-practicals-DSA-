SIZE = 10
EMPTY = None
DELETED = "DELETED"


class HashTable:
    def __init__(self):
        self.table = [EMPTY] * SIZE

    def hash_function(self, key):
        return key % SIZE

    def insert(self, key):
        index = self.hash_function(key)
        first_deleted = -1

        for i in range(SIZE):
            pos = (index + i) % SIZE

            if self.table[pos] == key:
                print("Key already exists!")
                return

            if self.table[pos] == DELETED and first_deleted == -1:
                first_deleted = pos

            if self.table[pos] is EMPTY:
                if first_deleted != -1:
                    self.table[first_deleted] = key
                else:
                    self.table[pos] = key

                print("Key inserted successfully!")
                return

        if first_deleted != -1:
            self.table[first_deleted] = key
            print("Key inserted successfully!")
        else:
            print("Hash table is full!")

    def search(self, key):
        index = self.hash_function(key)

        for i in range(SIZE):
            pos = (index + i) % SIZE

            if self.table[pos] is EMPTY:
                break

            if self.table[pos] == key:
                print("Key found at index:", pos)
                return

        print("Key not found!")

    def delete(self, key):
        index = self.hash_function(key)

        for i in range(SIZE):
            pos = (index + i) % SIZE

            if self.table[pos] is EMPTY:
                break

            if self.table[pos] == key:
                self.table[pos] = DELETED
                print("Key deleted successfully!")
                return

        print("Key not found!")

    def display(self):
        print("\nIndex : Value")
        for i in range(SIZE):
            value = self.table[i]

            if value is EMPTY:
                print(i, ": EMPTY")
            elif value == DELETED:
                print(i, ": DELETED")
            else:
                print(i, ":", value)


h = HashTable()

while True:
    print("\n----- HASH TABLE MENU -----")
    print("1. Insert a key")
    print("2. Search a key")
    print("3. Delete a key")
    print("4. Display the table")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            key = int(input("Enter key to insert: "))
            h.insert(key)

        elif choice == 2:
            key = int(input("Enter key to search: "))
            h.search(key)

        elif choice == 3:
            key = int(input("Enter key to delete: "))
            h.delete(key)

        elif choice == 4:
            h.display()

        elif choice == 5:
            print("Program terminated.")
            break

        else:
            print("Invalid choice! Enter 1 to 5.")

    except ValueError:
        print("Invalid input! Please enter an integer.")