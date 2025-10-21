from fastapi import FastAPI

# FastAPI動作確認用

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!"}