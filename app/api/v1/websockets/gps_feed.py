from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.cache.redis_client import redis_client
from app.cache.keys import GPS_UPDATES
import asyncio
import json
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.websocket("/gps")
async def gps_feed(websocket: WebSocket):
    await websocket.accept()
    pubsub = redis_client.pubsub()
    await pubsub.subscribe(GPS_UPDATES)
    
    try:
        while True:
            # Check for new messages from Redis Pub/Sub
            message = await pubsub.get_message(ignore_subscribe_messages=True)
            if message:
                await websocket.send_text(message["data"])
            await asyncio.sleep(0.1) # Prevent busy waiting
    except WebSocketDisconnect:
        logger.info("GPS WebSocket disconnected")
    finally:
        await pubsub.unsubscribe(GPS_UPDATES)
        await pubsub.close()
