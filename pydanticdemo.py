from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class Student(BaseModel):
    name:str = 'nitish'
    age:Optional[int] = None
    email:EmailStr
    cgpa:float = Field(gt=0,lt=10,default=7,description="A decimal value representing the cgpa of the student")

new_student = {'name':'Adity Raze','email':'aditya@gmail.com','cgpa':5.0}

student = Student(**new_student)
student_dict = dict(student)

print(student_dict['name'])

student_json = student.model_dump_json()
print(student_json)