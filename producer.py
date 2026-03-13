import json
import uuid
from datetime import datetime

import pika
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

credentials = pika.PlainCredentials('febrian', '1234')

users = {
    "febrian@email.com": {"password": "1234", "name": "Febrian"},
    "budi@email.com": {"password": "abcd", "name": "Budi"},
}


def publish(message: dict):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host='localhost', credentials=credentials)
    )
    channel = connection.channel()
    channel.queue_declare(queue='order_events')
    channel.basic_publish(
        exchange='',
        routing_key='order_events',
        body=json.dumps(message),
    )
    connection.close()


@app.post("/login")
async def login(request: Request):
    body = await request.json()
    email = body["email"]
    password = body["password"]

    user = users.get(email)
    if not user or user["password"] != password:
        return JSONResponse({"error": "Invalid credentials"}, status_code=401)

    return {"message": "Login successful", "name": user["name"], "email": email}


@app.post("/order", status_code=202)
async def create_order(request: Request):
    body = await request.json()

    order = {
        "order_id": str(uuid.uuid4())[:8],
        "email": body["email"],
        "item": body["item"],
        "quantity": body["quantity"],
        "total": body["quantity"] * body["price"],
        "created_at": datetime.now().isoformat(),
    }

    publish({
        "event": "order.created",
        "timestamp": datetime.now().isoformat(),
        "data": order,
    })

    return {"message": "Order accepted, processing in background", "order": order}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3000)
