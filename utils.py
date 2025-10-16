<<<<<<< HEAD
import re

def validate_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def validate_phone(phone):
=======
import re

def validate_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def validate_phone(phone):
>>>>>>> e2214972d111e97a1dcd46a0e1c2e53a5ae707b5
    return re.match(r"^\d{10}$", phone)