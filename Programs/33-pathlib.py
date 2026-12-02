## Make use of OS module

import os

print("Current directory: ", os.getcwd())

print("Files: ", os.listdir("."))

print("File exists: ", os.path.exists("orders.json"))