# Practice on Python collections: lists, tuples, dictionaries, and nested structures

# ---------------- LISTS ----------------
# Create a list of fruits
fruits = ["apple", "mango", "banana", "pineapple", "strawberry"]

# Display the fruits list
print(fruits)

# Add a new fruit to the list
fruits.append("orange")
print(fruits)

# Remove the first fruit from the list using pop
fruits.pop(0)
print(fruits)


# ---------------- TUPLES ----------------
# Create a tuple of names
names = ("tamara", "ian", "george", "chebet")
print(names)

# Convert tuple to list to allow modification
x = list(names)
print(x)

# Add a new name to the list
x.append("koech")
print(x)

# Convert list back to tuple
names = tuple(x)
print(names)

# Create a single-item tuple
y = ("okumu",)

# Add a new value to the tuple using concatenation
names += y
print(names)

# Convert tuple to list to remove an item
z = list(names)
print(z)

# Remove a specific name
z.remove("okumu")
print(z)

# Convert back to tuple
names = tuple(z)
print(names)

# Combine two tuples
names1 = ("ryan", "mercy")
names3 = names + names1
print(names3)


# ---------------- DICTIONARIES ----------------
# Create a dictionary to store student information
student = {
    "name": "mercy",
    "age": 18,
    "school": "moringa"
}

# Display dictionary
print(student)

# Add a new key-value pair
student["class"] = "remote"
print(student)

# Update an existing value
student.update({"age": 22})
print(student)

# Add another key-value pair
student["namee"] = "ryan"
print(student)

# Access dictionary values
print("student age is:", student["name"])

x = student["name"]
print(x)

y = student.get("age")
print(y)

# Remove a key using del
del student["age"]
print(student)

# Remove a key using pop
student.pop("name")
print(student)

# Remove the last inserted item
student.popitem()


# ---------------- LIST OF DICTIONARIES ----------------
# Create a list containing multiple student dictionaries
students = [
    {
        "name": "tamara",
        "age": 23,
        "subjects": ["math", "eng", "chem"]
    },
    {
        "name": "tamara",
        "age": 23,
        "subjects": ["math", "eng", "chem"]
    }
]

# Update the name of the second student
students[1]["name"] = "Robert"

# Display the list of students
print(students)

# Access and display a single student dictionary
print(students[1])

# Loop through each student and display their details
for student in students:
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print("Subjects:")

    # Loop through the subjects list
    for subject in student["subjects"]:
        print(f" - {subject}")
    print()


# Add a new subject to the first student
students[0]["subjects"].append("history")
print(students[0])

# Remove a subject from the first student
students[0]["subjects"].remove("chem")
print(students[0])

# Remove a subject from the second student
students[1]["subjects"].remove("chem")
print(students[1])
