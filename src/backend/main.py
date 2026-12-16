from fastapi import FastAPI
# from backend.database import get_connection
from pydantic import BaseModel

app = FastAPI()

users = [
    {"id":1,"name":"Priyank"},
    {"id":2,"name":"Rahul"}
]

@app.get("/users")
def get_users():
    return users

@app.post("/users")    
def create_user(user:dict):
    users.append(user)
    return{"messsage":"user created","user":user}

@app.put("/users/{user_id}")
def update_user(user_id:int,updated_user:dict):
    for index,user in enumerate(users):
        if user["id"] == user_id:
            users[index] = updated_user
            return{"message":"user_replaced","user":updated_user}
    return {"message":"user not found"}        

@app.patch("/users/{user_id}")
def patch_user(user_id:int,updated_data:dict):
    for user in users:
        if user["id"] == user_id:
            user.update(updated_data)
            return {"message":"User updated","user":user}
    return {"message":"user not found"}        

@app.delete("/users/{user_id}")
def delete_user(user_id:int):
    for user in users:
        if user["id"]== user_id:
            users.remove(user)
            return {"message":"User deleted"}
    return {"message":"user not found"}        

@app.get("/users/{user_id}")     
def get_details(user_id:int):
    for user in users:
        if user["id"] == user_id:
            return {
                "id":user["id"],
                "name":user["name"]
            }
    return {"message":"user not found"}        


# Use of request body and response model

class ChatRequest(BaseModel):
    message:str
    user_id:int

class ChatResponse(BaseModel):
    response:str
    conversation_id:str

app.post("/chat",response_model=ChatResponse)    
def chat(request:ChatRequest):
    return{
        "response":f"you asked{request.message}",
        "conversation_id":"conv123"
    }
