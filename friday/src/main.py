from fastapi import FastAPI
from pydantic import BaseModel,Field

app = FastAPI(title="Friday API")

class bodyIn(BaseModel):
    name: str
    age: int

@app.post("/sawaddee")
def sawaddee (body: bodyIn):
    return { "message": body.name}

@app.get("/")
def hellofriday():
    return { "message" : "Hello friday" }

@app.get("/hello")
def hello2():
    return { "message" : "Hello" }


    