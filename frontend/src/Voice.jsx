import { useState, useRef } from "react";

export default function Voice() {
  const [active, setActive] = useState(false);
  const [log, setLog] = useState([]);
  const wsRef = useRef(null);
  const ctxRef = useRef(null);
  const streamRef = useRef(null);
  const nextTimeRef = useRef(0);

  async function start() {
    const ws = new WebSocket("ws://localhost:8000/ws/voice");
    ws.binaryType = "arraybuffer";
    wsRef.current = ws;

    const audioCtx = new AudioContext({ sampleRate: 16000 });
    ctxRef.current = audioCtx;
    nextTimeRef.current = audioCtx.currentTime;

    ws.onmessage = (event) => {
      if (typeof event.data === "string") {
        const msg = JSON.parse(event.data);
        setLog((l) => {
          const last = l[l.length - 1];
          if (last && last.role === msg.role) {
            return [...l.slice(0, -1), { role: msg.role, text: last.text + msg.text }];
          }
          return [...l, msg];
        });
      } else {
        const pcm16 = new Int16Array(event.data);
        const float32 = new Float32Array(pcm16.length);
        for (let i = 0; i < pcm16.length; i++) {
          float32[i] = pcm16[i] / 32768;
        }
        const buf = audioCtx.createBuffer(1, float32.length, 24000);
        buf.getChannelData(0).set(float32);
        const src = audioCtx.createBufferSource();
        src.buffer = buf;
        src.connect(audioCtx.destination);
        const startAt = Math.max(audioCtx.currentTime, nextTimeRef.current);
        src.start(startAt);
        nextTimeRef.current = startAt + buf.duration;
      }
    };

    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    streamRef.current = stream;
    await audioCtx.audioWorklet.addModule("/mic-processor.js");
    const source = audioCtx.createMediaStreamSource(stream);
    const node = new AudioWorkletNode(audioCtx, "mic-processor");
    node.port.onmessage = (e) => {
      if (ws.readyState === WebSocket.OPEN) ws.send(e.data);
    };
    source.connect(node);
    setActive(true);
  }

  function stop() {
    wsRef.current?.close();
    streamRef.current?.getTracks().forEach((t) => t.stop());
    ctxRef.current?.close();
    setActive(false);
  }

  return (
    <div style={{ padding: "1rem", borderTop: "1px solid #ddd", marginTop: "1rem" }}>
      <h3>🎙️ Live Voice Tutor</h3>
      <button onClick={active ? stop : start}>
        {active ? "Stop Voice" : "Start Voice"}
      </button>
      <div style={{ marginTop: "0.75rem", maxHeight: "200px", overflowY: "auto" }}>
        {log.map((m, i) => (
          <p key={i} style={{ margin: "0.25rem 0" }}>
            <strong>{m.role === "user" ? "You" : "AI"}:</strong> {m.text}
          </p>
        ))}
      </div>
    </div>
  );
}
