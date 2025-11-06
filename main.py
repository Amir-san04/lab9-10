from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Добро пожаловать в мой проект на FastAPI!"}


@app.get("/about")
def about():
    return {"info": "Это тестовое приложение для лабораторной работы 9-10"}
