import secrets
import string
import random

class PasswordGenerator():
    def __init__(self):
        self.lower = string.ascii_lowercase
        self.upper = string.ascii_uppercase
        self.digits = string.digits
        self.special_symbols = "!@#$%^&*()_+-=/№;'}{[]<>`?.,"
    
    def generate(self, length):
        password = []

        filling_the_ballance = self.lower,self.upper,self.digits,self.special_symbols

        password.append(secrets.choice(self.digits))
        password.append(secrets.choice(self.upper))
        password.append(secrets.choice(self.lower))
        password.append(secrets.choice(self.special_symbols))

        balance = length - len(password)

        for i in range(balance):
            password.append(secrets.choice(filling_the_ballance))
        
        random.shuffle(password)
        random.shuffle(password)
        random.shuffle(password)

        return ''.join(password)

gen = PasswordGenerator()
print("Password generator")

length = int(input("Enter the desired password length: "))
res = gen.generate(length)
print(f"Password generated! Your password: {res}")