from fastapi import FastAPI, Request
app = FastAPI()
@app.get("/")
def read_root():
    print("hi")
    return {"message 1": "API local funcionando correctamente 1....."}

@app.post("/webhook")
async def receive_webhook(request: Request):
    data = await request.json()
    print("Webhook recibido:", data)
    print("segundo sub recibido:", data)
    return {"status": "ok"}