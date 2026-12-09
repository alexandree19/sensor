from pathlib import Path

from fastapi import FastAPI, HTTPException

app = FastAPI()

FICHEIRO = Path(__file__).parent / "sensores.json"

def carregar_sensores():
    with open(FICHEIRO, encoding="utf-8") as f:
        return json.load(f)["sensores"]


@app.get("/")
async def root():
    return {"data": "07_12_2026 0800","leitura": "20"}
    

@app.get("/1200")
async def root():
    return {"data": "07_12_2026 1200","leitura": "22"}

    
@app.get("/sensor/{sensor_id}")
async def get_sensor(sensor_id: int):
    return {"sensor_id": sensor_id, "status": "active"}


@app.get("/sensor/{sensor_id}/detalhes")
async def get_sensor_detalhes(sensor_id: int):
    for s in carregar_sensores():
        if s["id"] == sensor_id:
            return s
    raise HTTPException(status_code=404, detail="Sensor não encontrado")