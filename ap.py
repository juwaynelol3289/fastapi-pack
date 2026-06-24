from fastapi import FastAPI, Header

app = FastAPI()

@app.get("/user")
def get_user(user_agent: str = Header()):
    return {"user_agent": user_agent}