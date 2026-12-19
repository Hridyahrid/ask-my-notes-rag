# voice.py - WebSocket bridge between the browser mic/speaker and Gemini Live
import asyncio
import json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from live_config import gemini, MODEL, CONFIG, answer_tool_call

router = APIRouter()


@router.websocket("/ws/voice")
async def voice_socket(ws: WebSocket):
    await ws.accept()
    async with gemini.aio.live.connect(model=MODEL, config=CONFIG) as session:

        async def browser_to_gemini():
            try:
                while True:
                    pcm_bytes = await ws.receive_bytes()
                    await session.send_realtime_input(
                        audio={"data": pcm_bytes, "mime_type": "audio/pcm;rate=16000"}
                    )
            except WebSocketDisconnect:
                pass

        async def gemini_to_browser():
            async for msg in session.receive():
                if msg.tool_call:
                    await answer_tool_call(session, msg.tool_call)
                    continue
                sc = msg.server_content
                if not sc:
                    continue
                if sc.input_transcription and sc.input_transcription.text:
                    await ws.send_text(json.dumps({"role": "user", "text": sc.input_transcription.text}))
                if sc.output_transcription and sc.output_transcription.text:
                    await ws.send_text(json.dumps({"role": "ai", "text": sc.output_transcription.text}))
                if sc.model_turn:
                    for part in sc.model_turn.parts:
                        if part.inline_data and part.inline_data.data:
                            await ws.send_bytes(part.inline_data.data)

        await asyncio.gather(browser_to_gemini(), gemini_to_browser())
