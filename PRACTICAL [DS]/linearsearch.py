n = int(input("Enter number of customer accounts: "))

ids = []

for i in range(n):
    x = int(input("Enter customer account ID: "))
    ids.append(x)

key = int(input("Enter customer ID to search: "))

found = False

for i in range(n):
    if ids[i] == key:
        print("Customer ID", key, "found at position", i + 1)
        found = True
        break

if found == False:
    print("Customer ID", key, "not found")