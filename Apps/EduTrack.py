import json

def menu():
    print("\n===== EduTrack =====")
    print("1. Add new student")
    print("2. Show data for student")
    print("3. Show all students")
    print("4. Exit\n")

def months():
    months = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]
    return months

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

            if name_student in students:
                print("Student already exists!")
                return

            student_data = {}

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

            students[name_student] = student_data

            with open("Students.json", "w") as file:
                json.dump(students, file, indent=4)
            print("\nAdd successfully ✅")
            break
        else:
            print("Student name cannot be empty!")
            continue
    
def grades():
    try:
        with open("Students.json", "r") as file:
            students = json.load(file)
    except FileNotFoundError:#if don't exist file
        print("Students file doesn't exist!")
        return
    except json.JSONDecodeError:
        print("Students.json contains invalid JSON!")
        return
        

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
        name = input("Enter student's full name: ").strip().title()

        if name:
            if choice == 1 :
                if name in students:
                    student_data = students[name]
                    while True:
                        month = input("Enter month for results: ").strip().capitalize()
                        if month not in months():
                            print("Choose between: ")
                            for i in months():
                                print(i)
                        else:
                            break
                        
                    month_data = student_data[month]
                    for i in month_data.items():
                        print(i)
                    break
                    
                else:
                    print("Student not found!")
                    return
            
            elif choice == 2 :
                if name in students:
                    student_data = students[name]

                    while True:
                        month = input("Enter month for results: ").capitalize().strip()
                        if month not in months():
                            print("Choose between: ")
                            for i in months():
                                print(i)
                        else:
                            break


                    month_data = student_data[month]

                    for i in month_data.items():
                        print(i)
                    print()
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
                            attendance = input(f"Did he attend the lesson{i}? ").lower().strip()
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

                else:
                    print("Student not found!")
                    return
                break
        
        else:
            print("Student name cannot be empty!")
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
            for i, name in enumerate(students.keys(), start=1):
                print(f"{i}. {name}")
        else:
            print("No students found!")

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
            grades()

        elif choose == 3:
            all_students()
        
        elif choose == 4:
            print("good bye 👋🏼")
            break
        else:
            print("choose between (1-4)")
            continue
        
if __name__ == "__main__":
    main()
