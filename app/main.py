import uuid

import httpx
from datetime import datetime
import logging

from fastapi import FastAPI


app = FastAPI()
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s"
)


@app.get("/")
async def root():
    return {"spanId": uuid.uuid4(), "timestamp": datetime.now().isoformat()}


@app.get("/posts/{postId}")
async def get_post(postId: str):
    span_id = uuid.uuid4()
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"https://jsonplaceholder.typicode.com/posts/{postId}"
            )
            logging.info(f"\n\nResponse: {response.json()}\n\n")
            post = response.json()
            return {
                "spanId": span_id,
                "timestamp": datetime.now().isoformat(),
                "post": post,
            }
    except Exception as e:
        logging.error(f"\n\nException: {e}\n\n")
        return {
            "spanId": span_id,
            "timestamp": datetime.now().isoformat(),
            "error": str(e),
        }
