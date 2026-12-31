first= input("Enter first name:")
last= input("Enter last name:")
name= first +" "+  last
print("The length is:",len(name))
print("First character:",name[0])
print("Second character:",name[1]) 
print("Character at index 5:",name[6])
print("Last character:",name[-1 ])

s= "NepathyaCollege"
print(s[1:4])        # ans= epa index 1 include but 4 not include
print(s[::-1])       # reverse the string
print(s[::-2])       # reverse but remove 1 character each after every character line by line


fruits= "Apple Banana Orange"
final= fruits.split(" ")
print(final)


username= "anmolbhandari123@gmail.com"
final_username= username.split("@")
print(final_username)

#a*******@gmail.com
email= input("Enter you email:")
username,domain= email.split("@")
masked_email= username[0]+ "X"*(len(username)-1)+"@"+domain
print(f"Masked email: {masked_email}")

#
url= "anmolbhandari123"
print(url.startswith("anmol"))
print(url.endswith("23"))
print(url.capitalize())
print(url.strip())    #remove beginningand end space
