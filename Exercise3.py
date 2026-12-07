# print all odd numbers
for i in range(1,21,2):
    # if(i%2!=0):
        print(i)

print()
# table of 57

for i in range(1,11):
    print(57*i)
    
print()
# all multiples of 3 from 1 to 50 but skip 15

for i in range(1,51):
    if(i==15) :continue
    if(i%3==0):
        print(i)
        

# take 2 integers find the first number bw 1 to 1000    that is divisible by both

a= int(input("enter num 1 \n"))
b= int(input("enter num 2 \n "))

for i in range(1,1001):
    if(i%a==0 and i%b==0):
        print(i)
        break
