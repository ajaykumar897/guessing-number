import random 
import string

char_values= string.ascii_letters+string.punctuation+string.digits 

password_generator="" 

for i in range(12):

    password_generator+= random.choice(char_values)
    
print(password_generator)