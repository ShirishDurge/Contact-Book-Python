# Problem ONE : Find the First Non-Repeating Character
# Char = input("Enter the Word")
# l = []
# for i in range(len(Char)):
#     l.append(Char[i])
# # print(l)
# for  ch in l:
#     # print(l.count(ch))
#     if l.count(ch) == 1:
#      print(f"First none Repeating Character:{ch}")
#      break
# else:
#     print(None)

def Add_contact():
   try:
    name = str(input("Enter Name:"))
    # print(type(name))  String
    phone = int(input("Enter Phone:"))
    # print(phone)
    while phone > 9999999999 or phone < 1000000000: 
      print("Number is Not Valid Please Enter Proper !0 digit Number")
      phone = int(input("Enter Phone:"))
    city = input("Enter City:")
    print(name,phone,city)
    print("Contact Saved Successfully!!!")
    with open("contact.txt", "a") as txt_file:
     txt_file.write(f"{name} - {phone} - {city}\n")
   except ValueError: 
    print("Enter The Valid Number")
   

def All_contact():
 with open("contact.txt" , "r" )  as  txt_file:
    content = txt_file.read()
    print(content)

def searchContact():
  searchName = input("Enter Name To Search: ")
  with open("contact.txt" , "r") as txt_file:
   allContact = txt_file.readlines()
   found = False
  for line in allContact:
     if searchName in line:
      print(f"Found:{line.strip()}")
      found = True
  if found == False:
      print(f"{searchName} not found")
   
  
while True:
 print("Welcome to Contact list")
 print("You Have Four Choices 1,2,3,4 \n 1 for Saving new Contact \n 2 for listing all contact \n 3 for Searching Contact \n 4 for massag")
 try:
  Choice_num = int(input("Enter your Choice: "))
  if Choice_num == 1:
    Add_contact()
  elif Choice_num == 2:
    All_contact() 
  elif Choice_num == 3:
   searchContact() 
  elif Choice_num == 4:
   print("Good BYE............!!!")  
   break
  else:
   print(f"Enter the valid Choice between {1 ,2 ,3 ,4} for the Contact Functions")
 except ValueError:
  print(" Please...!!!  Enter the Valid Input")
 except NameError:
  print(" Please...!!!  Enter the Valid Input")

  




  
 


