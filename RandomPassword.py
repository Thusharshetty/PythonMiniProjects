import random
import string

pasword_len=12
charValue=string.ascii_letters+string.digits+string.punctuation
# password=""

# for i in range(pasword_len):
#     password+=random.choice(charValue)

password="".join([random.choice(charValue) for i in range(pasword_len)])


print("your random password is:",password)