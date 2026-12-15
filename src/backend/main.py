from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return "the home page"

@app.get("/info")
def info():
    return "its information related to project"