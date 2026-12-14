N=int(input())
list=[]
biggest=0
evenCount=0

if N<=0:
    print("Invalid digit")
    exit()

for i in range(N):
    print("Enter a whole number: ")
    number=int(input())
    if number>0:
        list.append(number)
    if number<0:
        number=number**2
        number=number**0.5
    if number%2==0:
        evenCount+=1        

if list==[]:    
    print("There are not any positive numbers.")
else:
    for i in range(len(list)):
        print(list[i])

for i in range(len(list)):
    if list[i]>biggest:
        biggest=list[i]

print("The biggest number is:", biggest)
print("The count of even numbers is: " , evenCount)



