from fastapi import FastAPI, Response, Cookie

app = FastAPI()

@app.post("/set-cookie")
def set_cookie(response: Response):
    response.set_cookie(key="username", value="Juwayne")
    return {"message": "Cookie Set"}

@app.get("/get-cookie")
def get_cookie(username: str = Cookie(...)):
    return {"username": username}