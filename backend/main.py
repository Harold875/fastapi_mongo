from fastapi import FastAPI
from routers.tasks import router

app = FastAPI()

app.include_router(router)


@app.get('/')
def welcome():
    return {"message": "Bienvenido a FastAPI"}

