from fastapi import FastAPI, Depends

app = FastAPI()

def verify_user():
    return "Verified"

@app.get("/profile")
def profile(user=Depends(verify_user)):
    return {"status": user}