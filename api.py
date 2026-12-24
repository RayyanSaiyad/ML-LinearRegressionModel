from fastapi import FastAPI
from pydantic import BaseModel  # DEFINE STRUCTURE AND VALIDATION
import joblib 

app=FastAPI()

model = joblib.load("linearmodel.pkl")

class datascience(BaseModel):       
    StudyHours:float

#end point - testing(uvicorn working or not)
@app.get("/")
def testing():
    return {
        "message" : "server is running"
    }


@app.post("/insert")
def datainsert(x:datascience):      # x is object recives data
    
    marks = model.predict([[x.StudyHours]])

    return {

        "Your marks is" : marks,
    }
