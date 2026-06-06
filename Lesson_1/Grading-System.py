Subjects = [] #This is an empty list to store the details of each subject
print("This is a simple Grade Average Program")
name = input("What is your name? ")
Number_Subjects = int(input(f"How many Subjects do you do, {name}? "))
for i in range(Number_Subjects):
  Name_Subject = input(f"\nEnter the name of Subject {i+1}: ")
  Test1 = int(input("Enter your score On test 1: "))
  Test2 = int(input("Enter your score on test 2: "))
  Average = (Test1 + Test2) / 2
  Subject_detail = {"Name Subject": Name_Subject, "Test1": Test1, "Test2": Test2, "Average": Average}
  Subjects.append(Subject_detail)
for Subject in Subjects:
  print(f"Here is all the details you entered with the average ",Subjects)