# voice_agent.py - talk to your notes straight from the terminal
import asyncio
import pyaudio
from live_config import gemini, MODEL, CONFIG, answer_tool_call

FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE_IN = 16000   # mic input rate expected by Gemini Live
RATE_OUT = 24000  # audio output rate from Gemini Live
CHUNK = 1024

audio = pyaudio.PyAudio()
mic_stream = audio.open(
    format=FORMAT, channels=CHANNELS, rate=RATE_IN, input=True, frames_per_buffer=CHUNK
)
speaker_stream = audio.open(
    format=FORMAT, channels=CHANNELS, rate=RATE_OUT, output=True
)


async def send_mic(session):
    while True:
        data = await asyncio.to_thread(mic_stream.read, CHUNK, exception_on_overflow=False)
        await session.send_realtime_input(
            audio={"data": data, "mime_type": "audio/pcm;rate=16000"}
        )


async def receive_reply(session):
    async for msg in session.receive():
        if msg.tool_call:
            await answer_tool_call(session, msg.tool_call)
            continue
        sc = msg.server_content
        if not sc:
            continue
        if sc.input_transcription and sc.input_transcription.text:
            print(f"You: {sc.input_transcription.text}")
        if sc.output_transcription and sc.output_transcription.text:
            print(f"AI:  {sc.output_transcription.text}")
        if sc.model_turn:
            for part in sc.model_turn.parts:
                if part.inline_data and part.inline_data.data:
                    await asyncio.to_thread(speaker_stream.write, part.inline_data.data)


async def main():
    print("🎙️  Listening... Speak a question about your notes (Ctrl+C to stop).")
    async with gemini.aio.live.connect(model=MODEL, config=CONFIG) as session:
        await asyncio.gather(send_mic(session), receive_reply(session))


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        mic_stream.close()
        speaker_stream.close()
        audio.terminate()

