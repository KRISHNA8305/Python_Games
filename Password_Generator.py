import random
import string

def p_g(lenght = 15):
    if (lenght <= 8):
        print("Password is too short. Try Again!!")

    l = string.ascii_lowercase
    u = string.ascii_uppercase
    d = string.digits
    s = string.punctuation

    password = [
        random.choice(l),
        random.choice(u),
        random.choice(d),
        random.choice(s)
        ]

    a_c = l + u + d + s
    password += random.choices(a_c, k = lenght - 8)

    random.shuffle(password)
    return ''.join(password)

password_1 = p_g(12)
print("Password Generated.", password_1)