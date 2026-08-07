from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"hello": "welcome to the class"} 

@app.get("/lucky")
def info():
    return {"hello": "welcome to the class lucky"} 