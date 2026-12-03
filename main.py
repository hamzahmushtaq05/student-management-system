students = [
    {
        "id": 1,
        "name": "Ali",
        "age": 20,
        "grades": [85, 90, 78]
    },
    {
        "id": 2,
        "name": "Sara",
        "age": 21,
        "grades": [95, 88, 92]
    }
]

def edit_student_name(student_to_edit, student_new_name):
    new_name_valid , new_name_result = validate_name(student_new_name)
    if not new_name_valid:
        return False , new_name_result
    else:
        student_to_edit["name"] = new_name_result
        return True, new_name_result
           
def edit_student_age(student_name, students):
    student_to_edit = search_student(student_name, students)
    if student_to_edit is None:
        print("Student not found.")
        return
    else:
        check_age_valid = False
        while not check_age_valid:
            try:
                new_age = int(input("Enter new age: "))
                if new_age < 0:
                    print("Age cannot be negative. Please enter a valid age.")
                    continue
                check_age_valid = True
            except ValueError:
                print("Invalid input. Please enter a valid integer for age.")
        student_to_edit["age"] = new_age
        print(f"Student age updated to {new_age} successfully.")       
#fix input       
def edit_student_grades(student_name, students):
    student_to_edit = search_student(student_name, students)
    if student_to_edit is None:
        print("Student not found.")
        return
    else:
        check_grades_valid = False
        while not check_grades_valid:
            try:
                new_grades = list(input("Enter new grades (comma-separated): ").split(','))
                new_grades = new_grades[:3]
                new_grades = list(map(int, new_grades))         
                while len(new_grades) < 3:
                    missing_grades = 3 - len(new_grades)
                    print(f"You have entered {len(new_grades)} grades. Please enter {missing_grades} more grade(s).") 
                    try:
                        additional_grades = list(input("Enter additional grades (comma-separated): ").split(','))
                        additional_grades = additional_grades[:missing_grades]
                        additional_grades = list(map(int, additional_grades))
                        new_grades.extend(additional_grades)
                    except ValueError:
                        print("Invalid input. Please enter valid integers for grades.")
                for index in range(len(new_grades)):
                    while new_grades[index] < 0 or new_grades[index] > 100:
                        print("Grades must be between 0 and 100. Please enter valid grades.")
                        try:
                            new_grades[index] = int(input("Please enter a valid grade: "))
                        except ValueError:
                            print("Invalid input. Please enter valid integers for grades.")
                check_grades_valid = True
            except ValueError:
                print("Invalid input. Please enter valid integers for grades.")
        student_to_edit["grades"] = new_grades
        print(f"Student grades updated to {new_grades} successfully.")


def search_student(student_name, student_id,  students):
    check_valid_id , id_result = validate_id(student_id)
    if not check_valid_id:
        return False , "id" +  id_result
    check_name_valid , name_result = validate_name(student_name)
    if not check_name_valid:
        return False ,"name " + name_result 
    student_found = None
    for student in students:
        if student["name"] == name_result and student["id"] == id_result:
            student_found = student
            return True, student_found

   
def find_avg(student):
    if not student["grades"] :
        return 0
    return sum(student["grades"]) / len(student["grades"])


def check_password(password):
    correct_pass = "Admin"
    if password == correct_pass:
            return True
    return False 

def display_all_students(students):
    if not students:
        print("No students found.")
        return
    for student in students:
        avg = find_avg(student)
        if avg >= 50:
            status = "Passed"
        else:
            status = "Failed"
        print(f"Student ID: {student['id']} \nName: {student['name']} \nAge: {student['age']} \nGrades: {student['grades']} \nAverage: {avg} \nStatus: {status}\n")


def display_student_info(student_name, student_id, students):
    display = search_student(student_name, student_id, students)
    if display is None:
        print("Student not found.")
        return
    else:
        avg = find_avg(display)
        if avg >= 50:
            status = "Passed"
        else:
            status = "failed"
        print(f"Student ID: {display['id']} \nName: {display['name']} \nAge: {display['age']} \nGrades: {display['grades']} \nAverage: {avg} \nStatus: {status}")

def Delete_student(student_name, students):
    student_to_delete = search_student(student_name, students)
    if student_to_delete is None:
        print("Student not found.")
        return
    else:
        students.remove(student_to_delete)
        print(f"Student {student_name} deleted successfully.")

def validate_id(student_id):
    try:
        fixed_id = int(student_id)
    except ValueError:
        return False , "not_number"
    if fixed_id <= 0:
        return False , "not_positive"
    return True , fixed_id

def validate_age(age):
    try:
        fixed_age = int(age)
    except ValueError:
        return False , "age must be a number"
    if fixed_age < 0:
        return False , "age must be positive"
    elif fixed_age > 22:
        return False , "age must be less than 22"
    return True , fixed_age


def validate_grades(grades):
    if not grades:
        return False , "empty grades"
    all_grades = list(grades.split(','))
    student_grades = all_grades[:3]
    discarded_grades = all_grades[3:]
    if discarded_grades:
        print(f"Warning: You entered more than 3 grades. Only the first 3 grades will be considered: {student_grades}. The following grades will be discarded: {discarded_grades}")
    try:
        student_grades = list(map(int, student_grades))
    except ValueError:
        print("Invalid input. Please enter valid number for grades.")
        return False ,"input is not a number"
    else:
        if len(student_grades) < 3:
            return False , str(3 - len(student_grades))
        else:
            for index in range(len(student_grades)):
                if student_grades[index] < 0 or student_grades[index] > 100:
                    return False , "input is not in range(0-100)"
        return True ,student_grades
        
        
    

def add_student(students, student_name, student_age, student_grades):
    student_id = max(student['id'] for student in students) + 1 if students else 1
    check_age_valid , age_result= validate_age(student_age)
    if not check_age_valid:
        return False , age_result
    check_grades_valid , grades_result  = validate_grades(student_grades)
    if not check_grades_valid:
        return False ,"grades " + grades_result
    check_name_valid , name_result = validate_name(student_name)
    if not check_name_valid:
        return False ,"name " + name_result 
    new_student = {"id": student_id, "name": name_result, "age": age_result, "grades": grades_result}
    students.append(new_student)
    print(f"Student {student_name} has been added")
    return True, new_student

    
def normalize_name(name):
    fixed_name = name.strip().title()
    return fixed_name


def validate_name(name):
    fixed_name = normalize_name(name)
    if len(fixed_name) < 2 or len(fixed_name) > 50:
        return False , "not_2-50_range"
    allowed_chars = fixed_name.replace("-", "").replace("'", "").replace(" ","").lower()
    if not allowed_chars.isalnum() or not allowed_chars.isalpha():
        return False , "nums_Special_chars"
    return True , fixed_name
    
 
def display_passed_students(students):
    passed_students = [student for student in students if find_avg(student) >= 50]
    if not passed_students:
        print("No passed students found.")
        return
    for student in passed_students:
        avg = find_avg(student)
        if avg >= 87:
            status = "Passed (Honor)"
        else:
            status = "Passed"
        print(f"Student ID: {student['id']} \nName: {student['name']} \nAge: {student['age']} \nGrades: {student['grades']} \nAverage: {avg} \nStatus: {status}\n")  
        


def display_failed_students(students):
    failed_students = [student for student in students if find_avg(student) < 50]
    if not failed_students:
        print("No failed students found.")
        return
    for student in failed_students:
        avg = find_avg(student)
        print(f"Student ID: {student['id']} \nName: {student['name']} \nAge: {student['age']} \nGrades: {student['grades']} \nAverage: {avg} \nStatus: Failed\n")
         

def display_honor_students(students):
    honor_students = [student for student in students if find_avg(student) >= 87]
    if not honor_students:
        print("No honor students found.")
        return
    for student in honor_students:
        avg = find_avg(student)
        print(f"Student ID: {student['id']} \nName: {student['name']} \nAge: {student['age']} \nGrades: {student['grades']} \nAverage: {avg} \nStatus: Honor\n")
        

def display_valedictorian(students):
    if not students:
        print("No students found.")
        return
    valedictorian = max(students, key=find_avg)
    avg = find_avg(valedictorian)
    print(f"Valedictorian: \nStudent ID: {valedictorian['id']} \nName: {valedictorian['name']} \nAge: {valedictorian['age']} \nGrades: {valedictorian['grades']} \nAverage: {avg} \nStatus: Valedictorian\n")
            
while True:
    print("\n-----Student Management App-----\n1.Log in as Student\n2.Log in as Admin\n0.Exit\n")
    main_menu_op = input("input: ")
    if main_menu_op == "1":
        print("Student login selected.")
        while True:
            print("-----Student Menu----- \n1.View My Information \n0.Back to Main Menu \n")
            student_menu_op = input("input: ")
            if student_menu_op == "1":
                student_name = input("Enter your name: ")
                display_student_info(student_name, students)
            elif student_menu_op == "0":
                break
            else:
                print("Invalid option. Please try again.")
    elif main_menu_op == "2":
        print("Admin login selected.")
        for i in range(3):
            password = input("Enter password: ")
            check = check_password(password)
            if check == True:
                break
            else:
                continue
        if check == True:
            while True:
                print("\n-----Admin menu----- \n1.Student Management \n2.Student Reports \n0.Back to Main Menu \n") 
                admin_menu_op = input("input: ")
                if admin_menu_op == "1":
                    while True:
                        print("\n-----Student Management Menu----- \n1.Add Student \n2.Search Student \n3.Edit Student info \n4.Delete Student \n0.Back to Admin Menu \n")
                        student_management_menu_op = input("input: ")
                        if student_management_menu_op == "1":
                            student_name = input("Enter Student Name: ")
                            student_age = input("Enter Student Age: ")
                            student_grades = input("Enter the Student's 3 Grades (comma separated ex:90,100,80): ")
                            check_student_valid , student_result = add_student(students, student_name, student_age, student_grades)
                            while not check_student_valid:
                                if student_result.split()[0] == "grades":
                                    if student_result.split(maxsplit=1)[1] == "empty grades":
                                        print("Please enter grades")
                                        student_grades = input("Enter the Student's 3 Grades (comma separated ex:90,100,80): ")
                                        check_student_valid , student_result = add_student(students, student_name, student_age, student_grades)
                                    elif student_result.split(maxsplit=1)[1] == "input is not a number":
                                        print(f"{student_result} Please re enter grades")
                                        student_grades = input("Enter the Student's 3 Grades (comma separated ex:90,100,80): ")
                                        check_student_valid , student_result = add_student(students, student_name, student_age, student_grades)
                                    elif student_result.split(maxsplit=1)[1].isalnum():
                                        missing_num = int(student_result.split(maxsplit=1)[1])
                                        print(f"There is {missing_num} Missing Grades ")
                                        missing_grades ="," + input(f"Enter the Student's {missing_num} Grades (comma separated ex:90,100,80): ")
                                        student_grades += missing_grades
                                        check_student_valid , student_result = add_student(students, student_name, student_age, student_grades)
                                    elif student_result.split(maxsplit=1)[1] == "input is not in range(0-100)":
                                        print(f"{student_result.split(maxsplit=1)[1]} Please re enter Grades")
                                        check_student_valid , student_result = add_student(students, student_name, student_age, student_grades)
                                elif student_result.split()[0] == "age":
                                    print(f"{student_result.split(maxsplit=1)[1]} Please re enter age")
                                    student_age = input("Age: ")
                                    check_student_valid , student_result = add_student(students, student_name, student_age, student_grades)
                                elif student_result.split()[0] == "name":
                                    if student_result.split(maxsplit=1)[1] == "not_2-50_range":
                                        print("name must be in 2-50 chars range  please re enter name")
                                    elif student_result.split(maxsplit=1)[1] == "nums_Special_chars":
                                        print("name must not contain numbers or special letters only (-) and (') and spaces are allowed please re enter name")
                                    student_name = input("Name: ")
                                    check_student_valid , student_result = add_student(students, student_name, student_age, student_grades)
                            display_student_info(student_result["name"],student_result["id"], students)
                        elif student_management_menu_op == "2":
                            student_name = input("Enter your name: ")
                            display_student_info(student_name, students)
                        elif student_management_menu_op == "3":
                            while True:
                                print("\n-----Edit Student Info menu----- \n1.Edit Name \n2.Edit Age \n3.Edit Grades \n0.Back to Admin Menu")
                                edit_student_menu_op = input("input: ")
                                if edit_student_menu_op == "1":
                                    student_name = input("Enter the name of the student to edit: ")
                                    student_id = input("Enter the ID of the student to edit: ")
                                    valid_edit_student, edit_student_result = search_student(student_name, student_id, students)
                                    while not valid_edit_student:
                                        if edit_student_result.split()[0] == "id":
                                            if edit_student_result.split(maxsplit=1)[1] == "not_number":
                                                print("ID must be a number please re enter ID")
                                            elif edit_student_result.split(maxsplit=1)[1] == "not_positive":
                                                print("ID must be a positive number please re enter ID")
                                            student_id = input("ID: ")
                                            valid_edit_student, edit_student_result = search_student(student_name, student_id, students)
                                        elif edit_student_result.split()[0] == "name":
                                            if edit_student_result.split(maxsplit=1)[1] == "not_2-50_range":
                                                print("name must be in 2-50 chars range  please re enter name")
                                            elif edit_student_result.split(maxsplit=1)[1] == "nums_Special_chars":
                                                print("name must not contain numbers or special letters only (-) and (') and spaces are allowed please re enter name")
                                            student_name = input("Name: ")
                                            valid_edit_student, edit_student_result = search_student(student_name, student_id, students)
                                    display_student_info(student_name, students)
                                    edit_student_name(student_name, students)
                                elif edit_student_menu_op == "2":
                                    student_name = input("Enter the name of the student to edit: ")
                                    display_student_info(student_name, students)
                                    edit_student_age(student_name, students)
                                elif edit_student_menu_op == "3":
                                    student_name = input("Enter the name of the student to edit: ")
                                    display_student_info(student_name, students)
                                    edit_student_grades(student_name, students)
                                elif edit_student_menu_op == "0":
                                    break
                                else:
                                    print("Invalid option. Please try again.")
                        elif student_management_menu_op == "4":
                            student_name = input("Enter the name of the student to delete: ")
                            Delete_student(student_name, students)
                        elif student_management_menu_op == "0":
                            break
                        else:
                            print("Invalid option. Please try again.")
                elif admin_menu_op == "2":
                    while True:
                        print("\n-----View Student menu----- \n1.Display all Students \n2.Display Passed Students \n3.Display Failed Student \n4.Display Honor Students \n5.Display valedictorian \n0.Back to Admin Menu")
                        student_report_menu_op = input("input: ")
                        if student_report_menu_op == "1":
                            display_all_students(students)
                        elif student_report_menu_op == "2":
                            display_passed_students(students)
                        elif student_report_menu_op == "3":
                            display_failed_students(students)
                        elif student_report_menu_op == "4":
                            display_honor_students(students)
                        elif student_report_menu_op == "5":
                            display_valedictorian(students)
                        elif student_report_menu_op == "0":
                            break
                        else:
                            print("Invalid option. Please try again.")
                elif admin_menu_op == "0":
                    break
                else:
                    print("Invalid option. Please try again.")
        elif check == False:
            print("Incorrect password. Access denied.")
    elif main_menu_op == "0":
        print("Exiting the application.")
        break
    else:
        print("Invalid option. Please try again.")