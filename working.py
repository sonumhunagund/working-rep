name = input("Enter employee name: ")
wage = int(input("Enter daily wage: "))
days = int(input("Enter working days: "))

total = wage * days + 200

print("Employee Name:", name)
print("Total Wages: Rs.", total)