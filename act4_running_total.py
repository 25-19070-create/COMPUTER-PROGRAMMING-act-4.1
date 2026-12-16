
total = 0
items = 0

price = float(input("Price (0 to stop): "))

while price != 0:
    total += price
    items += 1
    price = float(input("Price (0 to stop): "))

print("Items:", items)
print("Total: {:.2f}".format(total))

if items > 0:
    average = total / items
    print("Average: {:.2f}".format(average))
else:
    print("Average: 0.00")
