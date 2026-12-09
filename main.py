from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root(nome: str = "Alexandre"):
    return {"message": f"Olá o meu nome é {nome}"}