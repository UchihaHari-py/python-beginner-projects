import secrets
import string
#password generator
def passgen(value):
    count=value
    password=""
    while count>0:
        count-=1
        ranchars=secrets.choice(string.punctuation+string.ascii_lowercase+string.ascii_uppercase+string.digits)
        password+=ranchars
    return password
try:
    #password length
    userlen=int(input("enter password length:").strip())
    if userlen>=8:
        print(f"Password: {passgen(userlen)}")
    else:
        print("password length is minimum 8")
except ValueError:
    print(f"invalid integers,please Try again!")
