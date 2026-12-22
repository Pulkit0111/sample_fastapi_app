from fastapi import FastAPI
import json

app = FastAPI(title = "My First Server")


@app.get("/health")
def health():
    return {
        "status": "OK",
        "message": "The server is working fine."
    }
    
@app.get("/users")
def get_users():
    with open("db.json", "r", encoding = "utf-8") as f:
        users = json.load(f)
    
    return {
        "message": "Here is your requested users data.",
        "users": users
    }

@app.get("/users/{user_id}")
def get_user(user_id: int):
    with open("db.json", "r", encoding = "utf-8") as f:
        users = json.load(f)
    
    for user in users:
        if user["id"] == user_id:
            return user