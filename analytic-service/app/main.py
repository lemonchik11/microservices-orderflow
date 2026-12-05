import asyncio
from contextlib import asynccontextmanager, suppress

from fastapi import FastAPI

from app.config import settings
from app.consumer import consume_events
from app.database import mongodb_client, events_collection


@asynccontextmanager
async def lifespan(_: FastAPI):
    task = asyncio.create_task(consume_events(events_collection))

    try:
        yield
    finally:
        task.cancel()
        with suppress(asyncio.CancelledError):
            await task
        await mongodb_client.close()



app = FastAPI(lifespan=lifespan)


@app.get('/events')
async def get_events(limit: int = 20):
    query = events_collection.find().sort('created_at', -1).limit(limit)
    events = await query.to_list(limit)
    for event in events:
        event['_id'] = str(event['_id'])
    return events