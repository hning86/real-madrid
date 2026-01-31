import json
import asyncio
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from debate_manager import DebateManager

app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def get_index():
    with open("static/index.html") as f:
        return HTMLResponse(content=f.read())

@app.get("/debate")
async def debate_stream(topic: str):
    manager = DebateManager()
    
    async def event_generator():
        try:
            async for turn in manager.run_debate(topic):
                # Send data as SSE
                yield f"data: {json.dumps(turn)}\n\n"
                # Small delay for visual effect in UI
                await asyncio.sleep(1)
            yield "data: {\"done\": true}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
