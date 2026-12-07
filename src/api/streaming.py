from fastapi import APIRouter
from fastapi.responses import StreamingResponse
import asyncio
router = APIRouter()

async def generate_response():
    messages = [
        "Welcome to Enterprise AI Platform.",
        "Analyzing customer information...",
        "Processing business insights...",
        "Analysis completed successfully."
    ]

    for message in messages:
        yield message + "\n"
        await asyncio.sleep(1)

@router.get("/stream")
async def stream_response():
    return StreamingResponse(
        generate_response(),
        media_type="text/plain"
    )