from fastapi import FastAPI
from routes import drivers, circuits, constructors, race

app = FastAPI()

app.include_router(drivers.router)
app.include_router(circuits.router)
app.include_router(constructors.router)
app.include_router(race.router)


@app.get("/")
def read_root():
    return {"mensaje": "API de F1 en línea y funcionando!"}
