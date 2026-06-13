print("To continue,You will have to enter the password.This is something you have to figure out.")
print("Password is between 1-10,is a multiple of 3 and is even.You have 3 tries.ENTER IN DIGIT(s)")
Password=6
access_granted=False
for i in range(3):
    Answer=int(input("Enter Password:"))
    if Answer==6:
        access_granted=True
        break
    else:
        print(f"Sorry.You have {2-i} tries remaining.")
if not access_granted:
    print("You have been locked out")
else:
    print("You may move on")
    Students=[]
    print("This is a student management system for teachers.First fill out a few details.")
    Assignment_Details=int(input("How much does the assignment count in the overall grade.(Write the digits only);"))
    if Assignment_Details>100:
        print("Assignment cannot be more than 100 percent")
    else:
        Midterm_Details=int(input("How much does the Midterm exam count in the overall grade.(Write the digits only):"))
        if Midterm_Details>100:
            print("Midterm exam cannot be more than 100 percent")
        else:
            Endterm_Details=int(input("How much does the Endterm exam count in the overall grade.(Write the digits only):"))
            if Endterm_Details>100:
                print("Endterm exam cannot be more than 100 percent")
            else:
                print("To continue now, add students.")
                Num_students=int(input('Enter how many students you want to add:'))
                for i in range(Num_students):
                    print(f"Student {i+1}")
                    Name=input("Enter the name of this student:")
                    Admission=input("Enter the Admission code of this student:")
                    Assignment=int(input("Enter the assignment grade:"))
                    Midterm=int(input("Enter the Midterm grade:"))
                    Endterm=int(input("Enter the Endterm grade:"))

                    AssignmentOutOf=int(input("Enter how much the assignment was out of:"))
                    MidtermOutOf=int(input("Enter how much the Midterm was out of:"))
                    EndtermOutOf=int(input("Enter how much the Endterm was out of:"))
                    AssignmentFinal=((Assignment/AssignmentOutOf)*100)*(Assignment_Details/100)
                    MidtermFinal=((Midterm/MidtermOutOf)*100)*(Midterm_Details/100)
                    EndtermFinal=((Endterm/EndtermOutOf)*100)*(Endterm_Details/100)
                    Final=AssignmentFinal+MidtermFinal+EndtermFinal



                    Student_Details={
                        'Name' : Name,
                        'Admission' : Admission,
                        'AssignmentFinal' : AssignmentFinal,
                        'MidtermFinal' : MidtermFinal,
                        'EndtermFinal' : EndtermFinal,
                        'Final': Final
                        }
                    Students.append(Student_Details)
                while True:
                    print('Now choose what you want to do at this point.')
                    print("1.Add extra students")
                    print("2.View students")
                    print("3.Exit")
                    Choice=int(input("Enter your choice from the above options.(Digit only)"))
                    if Choice==1:
                        Num_students2=int(input('Enter how many students you want to add'))
                        for i in range(Num_students2):
                            print(f" New Student {i+1}")
                            Name=input("Enter the name of this student:")
                            Admission=input("Enter the Admission code of this student:")
                            Assignment=int(input("Enter the assignment grade:"))
                            Midterm=int(input("Enter the Midterm grade:"))
                            Endterm=int(input("Enter the Endterm grade:"))

                            AssignmentOutOf=int(input("Enter how much the assignment was out of:"))
                            MidtermOutOf=int(input("Enter how much the Midterm was out of:"))
                            EndtermOutOf=int(input("Enter how much the Endterm was out of:"))
                            AssignmentFinal=((Assignment/AssignmentOutOf)*100)/Assignment_Details
                            MidtermFinal=((Midterm/MidtermOutOf)*100)/Midterm_Details
                            EndtermFinal=((Endterm/EndtermOutOf)*100)/Endterm_Details
                            Final=AssignmentFinal+MidtermFinal+EndtermFinal

                            if Final>100:
                                print("Error in processing your request")
                                break
                            elif Final>=80:
                                print("The grade is an A")
                            elif Final>=70:
                                print("The grade is a B")
                            elif Final>=60:
                                print("The grade is a C")
                            elif Final<=59:
                                print('This is poor.The grade is D or below')

                            Student_Details={
                                'Name' : Name,
                                'Admission' : Admission,
                                'AssignmentFinal' : AssignmentFinal,
                                'MidtermFinal' : MidtermFinal,
                                'EndtermFinal' : EndtermFinal,
                                'Final': Final
                                }
                            Students.append(Student_Details)
                    elif Choice==2:
                        print("Here is a list of all the Students:",Students)
                        Student_number=1
                        for student in Students:
                            print(f"Name of student {Student_number}:{student['Name']}")
                            print(f'Admission of student {Student_number}:{student["Admission"]}')
                            print(f"Assignment results out of the percentage you inputted for this student:{student["AssignmentFinal"]}")
                            print(f"Midterm results out of the percentage you inputted for this student:{student["MidtermFinal"]}")
                            print(f"Endterm results out of the percentage you inputted for this student:{student["EndtermFinal"]}")
                            print(f"Your final result based on all three:{student["Final"]}")
                    elif Choice==3:
                        print("Thank you for using student management system.")
                        print("Goodbye")
                        break



            






    