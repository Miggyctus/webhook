from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
 
app = FastAPI()
 
VERIFY_TOKEN = "EAALO6jkptXcBQJMpKpCZBU1LOq5fq2nLI98EcR6bKZBraOQLwilj2sdm5jQzD0INxwqklE7FfSudZB55P6HG5NPjhoE4D9ejwOZB5M6HPiMNTSUCnoDTVYAQwvIuokDOnVGM7Ix2WOw0aL5wmqrcxZB68xM7qOU1nMOyUi6Q2KSOSc2xKrZBZCTrG4MWVZCZBQgZDZD"
 
# Verificación inicial del webhook
@app.get("/webhook")
async def verify_webhook(request: Request):
    params = request.query_params
    mode = params.get("hub.mode")
    token = params.get("hub.verify_token")
    challenge = params.get("hub.challenge")
 
    if mode == "subscribe" and token == VERIFY_TOKEN:
        print("Webhook verificado correctamente")
        return PlainTextResponse(content=challenge, status_code=200)
 
    return PlainTextResponse(content="Forbidden", status_code=403)
 
 
# Recepción de eventos (mensajes, grupos, etc.)
@app.post("/webhook")
async def receive_webhook(request: Request):
    payload = await request.json()
    print("EVENTO RECIBIDO:")
    print(payload)
    return {"status": "ok"}