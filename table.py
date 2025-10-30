data = [
    ["ID", "Name", "Age"],
    [1, "Alice", 24],
    [2, "Bob", 30],
    [3, "Charlie", 28]
]

for row in data:
    print("{:<5} {:<10} {:<5}".format(*row))