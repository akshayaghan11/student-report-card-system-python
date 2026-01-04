

studentl = []

def adds():
    n = int(input("Enter how many students data you are going to store : "))
    
    for i in range(n):
        print(f"\nEnter details of student {i+1}: ")
        name = input("Enter the student name: ")
        rollno = int(input("Enter student roll no. : "))
        marks = int(input("Enter the marks out of 100 : "))

        studentd = {
            "name": name,
            "rollno": rollno,
            "marks": marks
        }

        studentl.append(studentd)

    print("\nStudents added successfully!")

def cal():
    rn = int(input("Enter roll number to generate report card: "))

    print("\n===== REPORT CARD =====")
    
    # search for student
    for s in studentl:
        if s["rollno"] == rn:
            marks = s["marks"]
            print(f"Name : {s['name']}")
            print(f"Roll no. : {rn}")
            print("----------------------")
            print(f"Marks: {marks}")

            print("Grade: ", end="")

            if 90 <= marks <= 100:
                print("A+")
            elif 80 <= marks < 90:
                print("A")
            elif 70 <= marks < 80:
                print("B")
            elif 60 <= marks < 70:
                print("C")
            else:
                print("D")
    
    print("----------------------") 

def display():
    print("\nAll Students:")
    for s in studentl:
        print(s)

def main():
    while True:
        print("\n1. Add students")
        print("2. View all students")
        print("3. Generate Report Card")
        print("4. Exit")

        a = int(input("\nEnter your choice: "))

        if a == 1:
            adds()
        elif a == 2:
            display()
        elif a == 3:
            cal()
        elif a == 4:
            print("Exiting...")
            break
        else:
            print("Enter valid input!")

main()
