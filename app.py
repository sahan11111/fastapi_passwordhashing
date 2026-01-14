import passlib
from passlib.hash import bcrypt



real_password="hello@123"


hashed_password=bcrypt.hash(real_password)
print(hashed_password)