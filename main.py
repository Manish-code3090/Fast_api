from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr

app = FastAPI();

class User(BaseModel):
    name : str 
    age : int= Field(ge=5, le=100)


users = {}

@app.get("/users")
def get_users():
    if len(users) == 0:
         return {"message" : "no user found"}
    return { "user" :users}

@app.post("/users")
def create_user(user :User):
    user_id = len(users) +1
    users[user_id] = user
    return {"message" : "user created", "user" : user}


@app.get("/users/{user_id}")
def getUserById(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code= 400,
            detail= "user id not found"
        )
    return {"message":"user found", "user" : users[user_id]}
    

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
            raise HTTPException(
                status_code= 400,
                detail= "user id not found"
            )
    del users[user_id]
    return {"message" : "user deleated"}