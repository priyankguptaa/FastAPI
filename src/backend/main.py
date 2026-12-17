from fastapi import FastAPI
# from backend.database import get_connection
from pydantic import BaseModel,Field,field_validator,model_validator
from backend.routers.main import main_router 

app = FastAPI()

app.include_router(main_router)

# users = [
#     {"id":1,"name":"Priyank"},
#     {"id":2,"name":"Rahul"}
# ]

# @app.get("/users")
# def get_users():
#     return users

# @app.post("/users")    
# def create_user(user:dict):
#     users.append(user)
#     return{"messsage":"user created","user":user}

# @app.put("/users/{user_id}")
# def update_user(user_id:int,updated_user:dict):
#     for index,user in enumerate(users):
#         if user["id"] == user_id:
#             users[index] = updated_user
#             return{"message":"user_replaced","user":updated_user}
#     return {"message":"user not found"}        

# @app.patch("/users/{user_id}")
# def patch_user(user_id:int,updated_data:dict):
#     for user in users:
#         if user["id"] == user_id:
#             user.update(updated_data)
#             return {"message":"User updated","user":user}
#     return {"message":"user not found"}        

# @app.delete("/users/{user_id}")
# def delete_user(user_id:int):
#     for user in users:
#         if user["id"]== user_id:
#             users.remove(user)
#             return {"message":"User deleted"}
#     return {"message":"user not found"}        

# @app.get("/users/{user_id}")     
# def get_details(user_id:int):
#     for user in users:
#         if user["id"] == user_id:
#             return {
#                 "id":user["id"],
#                 "name":user["name"]
#             }
#     return {"message":"user not found"}        


# # Use of request body and response model

# class ChatRequest(BaseModel):
#     message:str
#     user_id:int

# class ChatResponse(BaseModel):
#     response:str
#     conversation_id:str

# app.post("/chat",response_model=ChatResponse)    
# def chat(request:ChatRequest):
#     return{
#         "response":f"you asked{request.message}",
#         "conversation_id":"conv123"
#     }

# About pydantic
class Product(BaseModel):
    name:str
    price:float = 10
    quantity:int
    in_stock:bool
    description:str | None = None

# Field
class Student(BaseModel):
    name:str = Field(min_length=2)
    age:int = Field(ge = 10)

class Employee(BaseModel):
    name:str
    age:int
    salary:float

    @field_validator('name')
    @classmethod
    def validate_name(cls,value):
        value = value.upper()

        if " " in value:
            raise ValueError("username cannot be empty")

        return value

# About model validator 
class BankAccount(BaseModel):
    account_holder:str
    balance:float
    withdrawal_amount:float

    @model_validator(mode="after")
    def validate_amount(self):
        if self.withdrawal_amount > self.balance:
            raise ValueError("withdrawal amount sholud be less")
        return self

#Nested model
class Company(BaseModel):
    company_name:str
    location:str

class Employee(BaseModel):
    name:str
    age:int
    company:Company    

employe = Employee(name = "priyank",age = 18,company={"company_name":"eeds","location":"dehradun"})    

#Serialization 
class User(BaseModel):
    name:str
    age:int
    city:str

user = User(name = "priyank",age=18,city = "dehradun")

user_data = user.model_dump() # converts data to python dictionary
user_json = user.model_dump_json() # to converrts data to json string

#deserialization 
user_data = {
    "name": "Priyank",
    "age": 25,
    "city": "Dehradun"
}

user = user.model_validate(user_data) #from dictionary
user = user.model_validate_json(user_data) #from json



