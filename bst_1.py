# Student Management System

class Node: 

    def __init__(self, student_id, name, course, age):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.age = age
        self.left = None 
        self.right = None

class StudentBST: 

    def __init__(self): 

        self.root = None

    def insert(self, student_id, name, course, age): 

        if self.root is None: 
            self.root = Node(student_id, name, course, age)
            print("Student added successfully!")

        else: 
            self._insert(self.root, student_id, name, course, age)

    def _insert(self, current, student_id, name, course, age): 

        if student_id < current.student_id: 
            if current.left is None: 
                current.left = Node(student_id, name, course, age)
                print("Student added successfully!")

            else: 
                self._insert(current.left, student_id, name, course, age)

        elif student_id > current.student_id: 
            if current.right is None: 
                current.right = Node(student_id, name, course, age)
                print("Student added successfully!")

            else: 
                self._insert(current.right, student_id, name, course, age)

        else: 
            print("Student ID already exists!")

    def search(self, student_id): 

        current = self.root

        while current is not None:

            if student_id == current.student_id:
                print("Student found!")
                print("Name:", current.name)
                print("Course:", current.course)
                print("Age:", current.age)
                return

            elif student_id < current.student_id: 
                current = current.left

            else: 
                current = current.right

        print("Student not found!")

    def inorder(self, current): 

        if current is None: 
            return

        self.inorder(current.left)
        print(current.student_id, current.name, current.course, current.age)
        self.inorder(current.right)

    def display(self): 

        print("\nSTUDENT RECORDS")
        self.inorder(self.root)

students = StudentBST()

while True: 

    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add student")
    print("2. Search student")
    print("3. Display students")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        sid = int(input("Enter student ID: "))
        name = input("Enter name: ")
        course = input("Enter course: ")
        age = int(input("Enter age: "))

        students.insert(sid, name, course, age)

    elif choice == "2": 

        sid = int(input("Enter student ID to search: "))
        students.search(sid)

    elif choice == "3": 

        students.display()

    elif choice == "4": 
        print("Exiting Student Management System!")
        break

    else: 
        print("Invalid choice!")