from fastapi import FastAPI
from agent import app_instance

app = FastAPI(title="Project F.R.I.D.A.Y.")

@app.post("/chat")
async def chat(user_input: str):
    response = app_instance.invoke({"messages": [user_input]})
    return {"response": response["messages"][-1]}
