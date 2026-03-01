from fastapi import FastAPI

from routes.users_routes import users_router


app = FastAPI()
app.include_router(users_router)

@app.get("/")
def read_root():
    return {"Hello": "World"}
