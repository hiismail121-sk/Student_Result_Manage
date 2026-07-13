student={}

while True:
    print("\n----STUDENT MANAGER APP----")
    print("1. ADD STUDENT")
    print("2. View Students")
    print("3. Check marks")
    print("4. Exit")

    choice = input("Enter your choice:")

    #add student
    if choice=="1":
        name=input("enter student name:")
        marks=int(input("Enter marks:"))
        student[name] = marks
        print(f"{name}succesfully Added")

    #view students
    elif choice=="2":
        if not student:
            print("No student found")
        else:
            for name,marks in student.items():
                print(name, ":", marks)
    
    #view marks
    elif choice =="3":
       name= input("Enter student marks:")

       if name in student:
           marks = student[name]

           if marks>=40:
               print("PASS")
           else:
               print("FAIL")
       else:
        print("Student not found")
            
        
# exit
    elif choice=="4":
        print("Exiting...")
        break
    else:
        print("IN-VALID INPUT")

           

