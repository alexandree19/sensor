from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"data": "07_12_2026 0800","leitura": "20"}
    

@app.get("/1200")
async def root():
    return {"data": "07_12_2026 1200","leitura": "22"}
    
@app.get("/sensor/{sensor_id}")
async def get_sensor(sensor_id: int):
    return {"sensor_id": sensor_id, "status": "active"}