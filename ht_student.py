from random import choice


student ={}
while True:
    print("/n----STUDENT MANAGE APP----")
    print("1. ADD STUDENT")
    print("2.VIEW STUDENTS")
    print("3.VIEW RESULT")
    print("4.EXIT")

    choice ==input("Enter a choice:")
    if choice=="1":
        ht_number=int(input("Enter a valid 10 digit hall ticket number:"))
        if len(ht_number)==10:
            break
        print("IN-VALID HALL TICKET NUMBER")
    

        
        




 
 