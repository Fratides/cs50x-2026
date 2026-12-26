# list in -> phonebook.csv
import csv

file = open("phonebook.csv", "a")

name = input("Name: ")
number = input("Number: ")

writer = csv.writer(file)
writer.writerow([name, number])

file.close()



# people = [ # brackets = list
#     {"Name": "Kelly", "Number": "123-456-7890"},
#     {"Name": "David", "Number": "098-765-4321"},
#     {"Name": "Fratides", "Number": "555-555-5555"}
# ]

# name = input("Name: ")

# for person in people:
#     if person["Name"] == name:
#         number = person["Number"]
#         print(f"Found: {number}")
# else:
#     print("Not found")
