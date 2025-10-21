from fastapi import FastAPI

# FastAPI の動作確認

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!"}