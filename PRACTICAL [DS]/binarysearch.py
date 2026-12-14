n = int(input("Enter number of customer accounts: "))

ids = []

for i in range(n):
    x = int(input("Enter customer account ID: "))
    ids.append(x)

ids.sort()
print("Sorted IDs:", ids)

key = int(input("Enter customer ID to search: "))

low = 0
high = n - 1

found = False

while low <= high:
    mid = (low + high) // 2

    if ids[mid] == key:
        print("Customer ID", key, "found at position", mid + 1)
        found = True
        break

    elif key > ids[mid]:
        low = mid + 1

    else:
        high = mid - 1

if found == False:
    print("Customer ID", key, "not found")