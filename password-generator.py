import random

n = int(input("Enter the length of Password: "))

letters = [
'a','b','c','d','e','f','g','h','i','j','k','l','m',
'n','o','p','q','r','s','t','u','v','w','x','y','z',
'A','B','C','D','E','F','G','H','I','J','K','L','M',
'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
]

numbers = ['0','1','2','3','4','5','6','7','8','9']

symbols = ['!','@','#','$','%','^','&','*','(',')','-','_','+','=','?','/']


def generator():
    total_char = letters + numbers + symbols
    password = []
    
    for i in range(n):
        char = random.choice(total_char)
        password.append(char)
    print(f"Your Password is: {''.join(password)}")


generator()  



