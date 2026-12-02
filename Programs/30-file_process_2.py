## File Processing

with open("orders.txt", "r", encoding="utf-8") as file:

    content = file.read()

    print(content)

print("File Closed: ", file.closed)