# user_input = input("Enter Register Numnber: ")
# print(user_input)
# print("Type of input:", type(user_input))

# if user_input.isdigit():
#     print("You entered a number")
# else:
#     print("You entered a string.")

# print("characters in your input: ")
# i=0
# for char in user_input:
#     i=i+1
#     print(i,")" ,char)

# for i in range(15):
#     print(i)
# print("--------------------------------------------------------------")


# for i in range(1, 10, 2):
#     print(i)
# print("--------------------------------------------------------------")


# for i in range(1, 11, 1):
#     product=5*i
#     print("5 X ",i,"=",product)


#nested loop
# for i in range(3):
#     for j in range (3):
#         print(i, ":" , j)


# count=0
# for i in range(3):
#      for j in range (3):
#           for k in range(3):
#                print(i, ":", j, ":", k)
#                count=count+1
#           print("-----------")       
#      print("********************")       
# print("count: ",count)


# for i in range(10):
#     if i==5:
#         break   #stops loop
#     print(i)


# ...existing code...

for i in range(15):
    if i==2:
        continue
    print(i)

x=3
if(x>5):
    print("x is greater than 5")
else:
    print("x is less than or equal to 5")

mark = 85
if mark>=90:
    print("Grade A")
elif mark>=60:
    print("Grade B")
else:
    print("Grade C")
v1=1200
v2=12.23
v3="naveen"
v4=True
v5="true"

print(type(v1))
print(type(v2))
print(type(v3))
print(type(v4))
print(type(v5))