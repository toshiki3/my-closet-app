from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import clothes

app = FastAPI()

# CORS設定（Reactからアクセス可能）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(clothes.router)

@app.get("/")
def read_root():
    return {"message": "Hello, MyCloset!"}
