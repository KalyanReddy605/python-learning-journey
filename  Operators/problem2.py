
#Calculate simple interest.

principal = float(input("Please enter the principal: "))
rate = float(input("Please enter the rate: "))
time = float(input("Please enter the time: "))
simple_interest = (principal * rate * time)/100

print("Simple Interest:", simple_interest)
print("Total Amount:", principal + simple_interest)