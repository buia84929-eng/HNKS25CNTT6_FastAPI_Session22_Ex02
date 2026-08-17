from fastapi import FastAPI
from database import engine, Base
from routers import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Hệ thống MedCare API đang hoạt động."}