n = int(input("Enter number of employees: "))

salaries = []

for i in range(n):
    s = float(input("Enter salary of employee " + str(i + 1) + ": "))
    salaries.append(s)

print("Original salaries:", salaries)

# Selection Sort
for i in range(n - 1):
    min_index = i

    for j in range(i + 1, n):
        if salaries[j] < salaries[min_index]:
            min_index = j

    temp = salaries[i]
    salaries[i] = salaries[min_index]
    salaries[min_index] = temp

print("Salaries after Selection Sort:", salaries)

print("Top five highest salaries:")

count = 0
i = n - 1

while i >= 0 and count < 5:
    print(salaries[i])
    i = i - 1
    count = count + 1