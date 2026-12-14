n = int(input("Enter number of employees: "))

salaries = []

for i in range(n):
    s = float(input("Enter salary of employee " + str(i + 1) + ": "))
    salaries.append(s)

print("Original salaries:", salaries)

# Bubble Sort
for i in range(n - 1):
    for j in range(n - i - 1):
        if salaries[j] > salaries[j + 1]:
            temp = salaries[j]
            salaries[j] = salaries[j + 1]
            salaries[j + 1] = temp

print("Salaries after Bubble Sort:", salaries)

print("Top five highest salaries:")

count = 0
i = n - 1

while i >= 0 and count < 5:
    print(salaries[i])
    i = i - 1
    count = count + 1