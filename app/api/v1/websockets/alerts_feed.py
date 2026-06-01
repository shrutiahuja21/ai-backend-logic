from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.cache.redis_client import redis_client
from app.cache.keys import SHIPMENT_ALERTS
import asyncio
import json
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.websocket("/alerts")
async def alerts_feed(websocket: WebSocket):
    await websocket.accept()
    pubsub = redis_client.pubsub()
    await pubsub.subscribe(SHIPMENT_ALERTS)
    
    try:
        while True:
            message = await pubsub.get_message(ignore_subscribe_messages=True)
            if message:
                await websocket.send_text(message["data"])
            await asyncio.sleep(0.1)
    except WebSocketDisconnect:
        logger.info("Alerts WebSocket disconnected")
    finally:
        await pubsub.unsubscribe(SHIPMENT_ALERTS)
        await pubsub.close()
