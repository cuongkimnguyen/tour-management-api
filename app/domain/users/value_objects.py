from pydantic import BaseModel, EmailStr, constr

class Email(EmailStr):
    pass

class PasswordHash(constr(min_length=8)):
    pass