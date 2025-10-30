

from table import tabulate

data = [
    [1, "Alice", 24],
    [2, "Bob", 30],
    [3, "Charlie", 28]
]

headers = ["ID", "Name", "Age"]

print(tabulate(data, headers, tablefmt="grid"))