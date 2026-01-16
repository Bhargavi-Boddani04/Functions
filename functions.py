#functions
def details():
    user=input("Enter the username ")
    print(user)
    details()

    def vote():
        age=int(input("Enter age"))
        if age>=18:
            print("You are eligible to vote")
        else:
            print("You are not eligible to vote")
            vote()

    def add(num1,num2):
        print(num1+num2)
        add(5,10)
        add(5,7)

    def mul(num1,num2):
        return num1 * num2
    obj=mul(4,2)
    print(obj)

    def sample(a):
        return a
    obj1=sample("devi")
    print(obj1)

    #arbitary arguements
    def sample2(*b):
        print(b)


    sample2("Devi",24,5,2.5,"divya")

    #keyword arguements
    def sample3(**a):
        print(a)
    sample3(a=1,b=2,c=3)
    sample3(a=2)

    #default parameters
    def details2(user,id,dept):
        print(user,id,dept)

    details2("devi",201,"CST")

def details3(user=None,id=None,dept=None):
    print(user,id,dept)


details3("divya",201,"CST")
details3("devi",234)
details3("priya")

def discount(price,discount=1):
    discus_amount=(price * discount)/100
    final_price=discus_amount
    print(final_price)

    discount(1000,50)
    discount(1000,10)
    discunt(100)

    #variables
    balance =100
   def credit(amount):
    global balance
    user="Devi"
    print(user)
balance += amount
print(balance)
credit(50)
print(f"after credit {balance}")

#Calculator function

def add(a,b):
    print(f"{a} {b} add value is {a+b}")
    def sub(a,b):
        print(f"{a} {b} sub value is {a-b}")
        def mul(a,b):
            print(f"{a} {b} mul value is {a*b}")
    def expo(a,b):
        print(f"{a} {b} expo value is{a**b}")
    def div(a,b):
        print(f"{a} {b} div value is {a/b}")

    add(3,2)
    sub(3,2)
    mul(3,2)
    expo(3,2)
    div(3,2)

    def add2(c,d):
        print(f"{c}  {c} add value is {c+d}")
    def sub2(c,d):
        print(f"{c} {d} sub value is {c-d}")

    def add3(c,d):
        print(f"{c} {d} add value is{c+d}")
    def sub3(c,d):
        print(f"{c} {d} sub value is{c-d}")


    #Coding Exercise

    #Add Function

    def add_numbers(a,b):
        return a+b
    result=add_numbers(5,7)
    print(result)

#Square function
def square(x):
    return x * x

num2=5
print("Square of", num2,"is", square (num))


#Factorial Function
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n * factorial(n-1)
    num3=5
    print("Factorial of", num3,"is",factorial(num3))


#Maximun Function
def maximum(a,b):
    if a>b:
        return a
    else:
        return b
    num4=20
    num5=30
    print("Maximum is:",maximum(num4,num5))


#Reverse Function
def reverse_string(s):
    return s[::-1]
text="devi"
print("Original:",text)
print("Reversed:",reverse_string(text))


#Check Prime Funtion
def is_prime(n):
    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n % i==0:
            return False
        return True
    num=17
    if is_prime(num):
        print(num,"is a prime number")
    else:
        print(num,"is not a prime number")


#Fibonacci Function
def fibonacci(n):
    fib_seq=[]
    a,b = 0,1
    for_in range(n):
    fib_seq.append(a)
    a,b=b,a+b
    return fib_seq
terms=10
print("First",terms,"terms of Fibonacci sequence:",Fibonacci(terms))

#Palindrme Function
def is_palindrome(s):
    s=str(s)
    return s==s[::-1]

text="radar"
if is_palindrome(text):
    print(text,"is a palindrome")
else:
    print(text,"is not a palindrome")


num=121
if is_palindrome(num):
    print(num,"is not a palindrome")
else:
    print(num,"is not a palindrome")


#sum of squares function
def sum_of_squares(a,b):
    return a**b + b**2
num1=3
num2=5
print("Sum of squares:",sum_of_squares(num1,num2))


#Average Function
def average(numbers):
    return sum(numbers)/len(numbers)
nums=[10,20,30,40,50]
print("Average:",average (nums))

print("****************************ATM project without functions******************")

balance = 0

while True:
    #Display ATM menu
    print("\nATM Menu:")
    print("1.Credit")
    print("2.Debit")
    print("3.Balance")
    print("4.Exit")

    choice=input("Enter your choice (1-4):")

    #Credit option
    if choice=='1':
        amount=float(input("Enter amount to credit:"))
        if amount <=0:
            print("Please enter a positive amount.")


        else:
            balance+=amount
            print(f"Rs{amount}credit to your account.")

# Debit option
elif choice=='2':
amount=float(input("Enter amount to debit:"))
if amount<=0:
    print("Please enter a positive amount.")

elif amount>balance:
    print("Insufficient balance.")
else:
    balance-=amount
    print(f"Rs{amount} debited from your account.")

#Show balance
elif choice =='3':
print(f"Your current balance is: Rs {balance}")

#Exit
elif choice =='4':
print("Thank you for using thr ATM.Goodbye!")
break
#Invalid input
else:
print("Invalid choice.Please try again.")
