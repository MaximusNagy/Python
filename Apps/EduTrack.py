import json

def menu():
    print("\n===== EduTrack =====")
    print("1. Add new student")
    print("2. Show data for student")
    print("3. Show all students")
    print("4. Search student")
    print("5. Delete student")
    print("6. Exit\n")

def months():
    months = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]
    return months

def read_file():
    try:
        with open("Students.json", "r") as file:
            students = json.load(file)
    except FileNotFoundError:#if don't exist file
        print("Students file doesn't exist!")
        return
    except json.JSONDecodeError:# if file has error
        print("Students.json contains invalid JSON!")
        return
    if not students:
        print("No students found!")
        return   
    return students 

def add_student(months):
    while True:
        name_student = input("Enter student's full name: ").strip().title()
        if name_student:
            try:
                with open("Students.json", "r") as file:
                    students = json.load(file)
            except FileNotFoundError:
                students = {}
            except json.JSONDecodeError:
                print("Students.json contains invalid JSON!")
                return
            
            student_data = {
                "name": name_student
            }
            student_ids = [int(student_id) for student_id in students]

            if student_ids:
                roll_number = str(max(student_ids)+1)
            
            else:
                roll_number = "1"

            for month in months:
                student_data[month]={
                    "grade_month":0
                    }
                
                for i in range(1, 5):
                    student_data[month][f"Lesson {i}"] = {
                        "grade_lesson": 0,
                        "attendance": "❌",
                        "assignment": "❌"
                    }

            students[roll_number] = student_data

            with open("Students.json", "w") as file:
                json.dump(students, file, indent=4)
            print("\nAdd successfully ✅")
            break
        else:
            print("Student name cannot be empty!")
            continue
    
def student_details(student_data):
            for month in months():
                    month_data = student_data[month]

                    print(f"======= {month} =======")
                    print(f"Month grade: {month_data['grade_month']}")

                    for i in range(1, 5):
                        lesson = month_data[f"Lesson {i}"]
                        print(f"Lesson {i}")
                        print(f"Grade lesson: {lesson['grade_lesson']}")
                        print(f"Attendance: {lesson['attendance']}")
                        print(f"Assignment: {lesson['assignment']}\n")

def month_details(student_data, month):
    month_data = student_data[month]

    print(f"\n======= {month} =======")
    print(f"Month grade: {month_data['grade_month']}\n")

    for i in range(1, 5):
        lesson = month_data[f"Lesson {i}"]

        print(f"Lesson {i}")
        print(f"Grade: {lesson['grade_lesson']}")
        print(f"Attendance: {lesson['attendance']}")
        print(f"Assignment: {lesson['assignment']}\n")

def grades(students):
    print("\n1. Show student data")
    print("2. edit student data\n")

    while True:
        try:
            choice = int(input("Enter your choice "))
        except ValueError:
            print("Enter 1 or 2 only !")
            continue

        if choice not in (1, 2):
            print("Enter 1 or 2 only !")
            continue

        else:
            break
    
    while True:
        try:
            student_id = int(input("Enter the student ID: "))
        except ValueError:
            print("Numbers only")
            continue

        if str(student_id) in students:
            if choice == 1 :
                student_data = students[str(student_id)]
                print(f"Student Name: {student_data['name']}\n")
                while True:
                    month = input("Enter month for results: ").strip().capitalize()
                    if month not in months():
                        print("Choose between: ")
                        for i in months():
                            print(i)
                    else:
                        break

                month_details(student_data, month)
                break
                    
            elif choice == 2 :
                student_data = students[str(student_id)]
                print(f"Student Name: {student_data['name']}")
                while True:
                    month = input("Enter month for results: ").capitalize().strip()
                    if month not in months():
                        print("Choose between: ")
                        for i in months():
                            print(i)
                    else:
                        break


                month_data = student_data[month]

                month_details(student_data, month)
                while True:
                    try:
                        grade_month = float(input(f"Enter grade {month}: "))
                    except ValueError:
                        print("Numbers only!")
                        continue
                    if grade_month < 0:
                        print("Grade cannot be negative!")
                        continue
                    else:
                        break

                month_data["grade_month"] = grade_month

                for i in range(1,5):

                    lessons_data = month_data[f"Lesson {i}"]
                    while True:
                        try:
                            lessons = float(input(f"He got it in Lesson {i}? "))
                        except ValueError:
                            print("Enter numbers only!")
                            continue
                        if lessons < 0:
                            print("Grade cannot be negative!")
                            continue
                        else:
                            lessons_data["grade_lesson"] = lessons
                            break

                    while True:
                        attendance = input(f"Did he attend Lesson {i}? ").lower().strip()
                        if attendance in ("yes", "y"):
                            lessons_data["attendance"] = "✅"
                            break
                        elif attendance in ("no","n"):
                            lessons_data["attendance"] = "❌"
                            break
                        else:
                            print("enter yes or no (y,n)")
                            continue
                    while True:
                        assignment = input(f"Did he submit Assignment {i}?").strip().lower()
                        print()

                        if assignment in ("yes", "y"):
                            lessons_data["assignment"] = "✅"
                            break
                        elif assignment in ("no", "n"):
                            lessons_data["assignment"] = "❌"
                            break
                        else:
                            print("Enter yes or no (y/n)")


                with open("Students.json", "w") as file:
                    json.dump(students, file, indent=4)
                break
        
        else:
            print("Student not found!")
            continue
           
def all_students():
        try:
            with open("Students.json", "r") as file:
                students = json.load(file)

        except FileNotFoundError:#if don't exist file
            print("Students file doesn't exist!")
            return
        except json.JSONDecodeError:
            print("Students.json contains invalid JSON!")
            return
        if students:
            for roll_number, student in students.items():
                print(f"{roll_number}. {student['name']}")
        else:
            print("No students found!")

def search_student(students):
    choose = input("Do you want to search with ID or name: ").strip().lower()
    if choose == "id":
        try:
            student_id = int(input("Enter the student ID: "))
        except ValueError:
            print("Numbers only")
            return
        
        student_data = students.get(str(student_id))
        if student_data is None:
            print("We don't have this id")
            return
        
        student_details(student_data)
        
        
    elif choose == "name":
        student_name = input("Enter student name: ").strip().title()

        found = False
        for student_id, student_data in students.items():
            if student_data['name'] == student_name:
                found = True
                print(f"\nStudent ID: {student_id}")
                print(f"Student Name: {student_data['name']}")
                
                student_details(student_data)
        if not found:
            print("Name not found! ")
    else:
        print("Invalid choice!")

def delete_student(students):
    if not students:
        print("No students found!")
        return    
    
    for student_id, student_data in students.items():
        print(f"{student_id}. {student_data['name']}")

    try:
        choose = int(input("Enter number for student remove: "))
    except ValueError:
        print("Numbers only!")
        return

    if choose < 1 or choose > len(students):
        print("Invalid student number!")
        return

    delete_number = list(students)[choose-1]
    students.pop(delete_number)
    print(f"Deleted successfully student {delete_number}")

    with open("Students.json", "w") as file:
        json.dump(students, file, indent=4)

def main():
    while True:
        menu()

        try:
            choose = int(input("enter your choice: "))
        except ValueError:
            print("numbers only")
            continue

        if choose == 1:
            all_months = months()
            add_student(all_months)

        elif choose == 2:
            students = read_file()
            grades(students)

        elif choose == 3:
            all_students()    

        elif choose == 4:
            students = read_file()
            search_student(students)

        elif choose == 5:
            students = read_file()
            delete_student(students)

        elif choose == 6:
            print("Good bye 👋🏼")
            break

        else:
            print("choose between (1-6)")
            continue
     
if __name__ == "__main__":
    main()
