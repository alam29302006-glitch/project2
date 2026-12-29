import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="AegisPulse AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }
        .stApp {
            background: #040914;
            overflow: hidden;
        }
        iframe {
            border: none;
            width: 100vw !important;
            height: 100vh !important;
            display: block;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AegisPulse AI | Cyber Laptop & Mail Telemetry</title>
  <style>
    :root {
      --abyss: #040914;
      --neon-blue: #00d9ff;
      --phantom-green: #00ff9c;
      --crimson-alert: #ff2e63;
      --glass: rgba(7, 17, 35, 0.78);
      --line: rgba(0, 217, 255, 0.3);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    }

    html, body {
      width: 100%;
      height: 100%;
      background:
        radial-gradient(circle at 16% 14%, rgba(0, 217, 255, 0.14), transparent 42%),
        radial-gradient(circle at 86% 84%, rgba(0, 255, 156, 0.13), transparent 46%),
        var(--abyss);
      color: #edf8ff;
      display: flex;
      justify-content: center;
      align-items: center;
      overflow-x: hidden;
      padding: 16px;
      position: relative;
    }

    #gridLayer {
      position: fixed;
      inset: -40px;
      z-index: 0;
      pointer-events: none;
      background-image:
        linear-gradient(rgba(0, 217, 255, 0.07) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 255, 156, 0.06) 1px, transparent 1px);
      background-size: 46px 46px;
      mask-image: radial-gradient(circle at center, rgba(0,0,0,0.95) 28%, transparent 82%);
      transition: transform 0.2s ease-out;
    }

    #matrixCanvas, #meshCanvas {
      position: fixed;
      inset: 0;
      pointer-events: none;
    }

    #matrixCanvas { z-index: 1; opacity: 0.34; }
    #meshCanvas   { z-index: 2; }

    #aura {
      position: fixed;
      width: 470px;
      height: 470px;
      border-radius: 50%;
      background: radial-gradient(
        circle,
        rgba(0, 255, 156, 0.24) 0%,
        rgba(0, 217, 255, 0.18) 38%,
        transparent 72%
      );
      transform: translate(-50%, -50%);
      pointer-events: none;
      z-index: 3;
      mix-blend-mode: screen;
      transition: background 0.35s ease;
    }

    .shell {
      position: relative;
      z-index: 4;
      width: 100%;
      max-width: 820px;
      background: var(--glass);
      border: 1px solid var(--line);
      border-radius: 24px;
      padding: 28px 32px;
      backdrop-filter: blur(20px);
      box-shadow:
        0 0 40px rgba(0, 217, 255, 0.16),
        0 0 90px rgba(0, 255, 156, 0.1),
        inset 0 1px 0 rgba(255, 255, 255, 0.08);
      transform-style: preserve-3d;
      transition: transform 0.16s ease-out;
    }

    .shell::before {
      content: "";
      position: absolute;
      inset: 0;
      border-radius: 24px;
      padding: 1px;
      background: linear-gradient(
        135deg,
        rgba(0, 217, 255, 0.7),
        rgba(0, 255, 156, 0.16),
        rgba(0, 255, 156, 0.7)
      );
      -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
      -webkit-mask-composite: xor;
      mask-composite: exclude;
      pointer-events: none;
    }

    .top-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      margin-bottom: 18px;
      flex-wrap: wrap;
    }

    .brand-wrap {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    /* Animated Cyber Laptop Rig */
    .laptop-rig {
      width: 106px;
      height: 68px;
      position: relative;
      filter: drop-shadow(0 0 14px rgba(0, 217, 255, 0.35));
    }

    .laptop-screen {
      width: 84px;
      height: 54px;
      margin: 0 auto;
      background: #030c18;
      border: 2px solid var(--neon-blue);
      border-radius: 7px 7px 3px 3px;
      position: relative;
      overflow: hidden;
      box-shadow: inset 0 0 12px rgba(0, 255, 156, 0.25);
    }

    .screen-scanline {
      position: absolute;
      inset: 0;
      background: linear-gradient(
        to bottom,
        transparent 0%,
        rgba(0, 255, 156, 0.28) 50%,
        transparent 100%
      );
      height: 18px;
      animation: laptopScan 2.1s linear infinite;
    }

    @keyframes laptopScan {
      0% { transform: translateY(-20px); }
      100% { transform: translateY(56px); }
    }

    .screen-lines {
      padding: 7px 8px;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .code-bar {
      height: 3px;
      border-radius: 999px;
      background: var(--phantom-green);
      box-shadow: 0 0 6px var(--phantom-green);
      animation: codePulse 1.4s ease-in-out infinite alternate;
    }

    .code-bar:nth-child(2) { width: 72%; background: var(--neon-blue); animation-delay: 0.25s; }
    .code-bar:nth-child(3) { width: 88%; animation-delay: 0.5s; }
    .code-bar:nth-child(4) { width: 52%; background: var(--neon-blue); animation-delay: 0.75s; }

    @keyframes codePulse {
      from { opacity: 0.35; transform: scaleX(0.86); transform-origin: left; }
      to   { opacity: 1;    transform: scaleX(1);    transform-origin: left; }
    }

    .laptop-base {
      width: 104px;
      height: 8px;
      margin: 1px auto 0;
      background: linear-gradient(90deg, #0b243b, var(--neon-blue), #0b243b);
      border-radius: 0 0 9px 9px;
      box-shadow: 0 0 14px rgba(0, 255, 156, 0.4);
    }

    .laptop-base::after {
      content: "";
      display: block;
      width: 24px;
      height: 2px;
      margin: 0 auto;
      background: var(--phantom-green);
      border-radius: 0 0 4px 4px;
    }

    h1 {
      font-size: 1.8rem;
      font-weight: 800;
      letter-spacing: 0.6px;
      background: linear-gradient(90deg, var(--phantom-green), var(--neon-blue), #ffffff);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .tagline {
      font-size: 0.88rem;
      color: #9bc4dc;
      margin-top: 2px;
    }

    .telemetry-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 7px 14px;
      border-radius: 999px;
      font-size: 0.75rem;
      font-weight: 700;
      letter-spacing: 0.9px;
      color: var(--phantom-green);
      background: rgba(0, 255, 156, 0.09);
      border: 1px solid rgba(0, 255, 156, 0.45);
      box-shadow: 0 0 16px rgba(0, 255, 156, 0.22);
    }

    .dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--phantom-green);
      box-shadow: 0 0 10px var(--phantom-green);
      animation: blink 1.4s infinite ease-in-out;
    }

    @keyframes blink {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.35; transform: scale(0.75); }
    }

    /* Live Hacking Feed Bar */
    .terminal-strip {
      background: rgba(2, 9, 20, 0.92);
      border: 1px solid rgba(0, 255, 156, 0.28);
      border-radius: 12px;
      padding: 9px 14px;
      margin-bottom: 18px;
      font-family: "Consolas", "Fira Code", monospace;
      font-size: 0.78rem;
      color: var(--phantom-green);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      overflow: hidden;
    }

    .term-prefix {
      color: var(--neon-blue);
      font-weight: 700;
      white-space: nowrap;
    }

    .term-text {
      flex: 1;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .term-cursor {
      display: inline-block;
      width: 8px;
      height: 13px;
      background: var(--phantom-green);
      animation: cursorBlink 0.8s steps(1) infinite;
      vertical-align: middle;
    }

    @keyframes cursorBlink {
      50% { opacity: 0; }
    }

    .field {
      margin-bottom: 16px;
    }

    label {
      display: flex;
      justify-content: space-between;
      font-size: 0.76rem;
      font-weight: 700;
      letter-spacing: 1.2px;
      text-transform: uppercase;
      color: var(--neon-blue);
      margin-bottom: 7px;
    }

    .hint {
      color: var(--phantom-green);
      font-weight: 500;
      letter-spacing: 0.4px;
      text-transform: none;
    }

    input, textarea {
      width: 100%;
      background: rgba(4, 11, 24, 0.9);
      border: 1px solid rgba(0, 217, 255, 0.26);
      border-radius: 14px;
      padding: 13px 16px;
      color: #f2fbff;
      font-size: 0.96rem;
      outline: none;
      transition: border-color 0.25s ease, box-shadow 0.25s ease;
    }

    input:focus, textarea:focus {
      border-color: var(--phantom-green);
      box-shadow: 0 0 0 3px rgba(0, 217, 255, 0.16), 0 0 22px rgba(0, 255, 156, 0.25);
    }

    textarea {
      min-height: 136px;
      resize: vertical;
      line-height: 1.5;
    }

    .actions {
      display: flex;
      gap: 12px;
      margin-top: 6px;
      flex-wrap: wrap;
    }

    .btn-scan {
      flex: 1;
      min-width: 210px;
      padding: 14px 24px;
      border: none;
      border-radius: 14px;
      cursor: pointer;
      font-size: 0.96rem;
      font-weight: 800;
      letter-spacing: 1.2px;
      text-transform: uppercase;
      color: #03111c;
      background: linear-gradient(95deg, var(--neon-blue), var(--phantom-green));
      box-shadow: 0 0 24px rgba(0, 217, 255, 0.35), 0 0 36px rgba(0, 255, 156, 0.22);
      transition: transform 0.16s ease, box-shadow 0.25s ease;
    }

    .btn-scan:hover {
      transform: translateY(-2px);
      box-shadow: 0 0 30px rgba(0, 217, 255, 0.65), 0 0 48px rgba(0, 255, 156, 0.45);
    }

    .btn-ghost {
      padding: 13px 16px;
      border-radius: 14px;
      border: 1px solid rgba(0, 217, 255, 0.32);
      background: rgba(8, 22, 44, 0.72);
      color: #cceeff;
      cursor: pointer;
      font-size: 0.85rem;
      font-weight: 600;
      transition: all 0.2s ease;
    }

    .btn-ghost:hover {
      border-color: var(--phantom-green);
      color: var(--phantom-green);
      box-shadow: 0 0 16px rgba(0, 255, 156, 0.25);
    }

    .scanner-beam {
      display: none;
      margin-top: 18px;
      text-align: center;
      color: var(--phantom-green);
      font-size: 0.88rem;
      letter-spacing: 1px;
    }

    .beam-track {
      height: 5px;
      width: 100%;
      margin-top: 9px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.08);
      overflow: hidden;
      position: relative;
    }

    .beam-bar {
      position: absolute;
      height: 100%;
      width: 44%;
      background: linear-gradient(90deg, transparent, var(--neon-blue), var(--phantom-green), transparent);
      animation: beamSlide 1.05s infinite linear;
    }

    @keyframes beamSlide {
      from { left: -44%; }
      to { left: 100%; }
    }

    .verdict-panel {
      display: none;
      margin-top: 20px;
      padding: 20px;
      border-radius: 18px;
      border: 1px solid transparent;
      animation: riseIn 0.35s ease;
    }

    @keyframes riseIn {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .verdict-panel.fake {
      background: rgba(255, 46, 99, 0.14);
      border-color: var(--crimson-alert);
      box-shadow: 0 0 32px rgba(255, 46, 99, 0.3);
    }

    .verdict-panel.real {
      background: rgba(0, 255, 156, 0.11);
      border-color: var(--phantom-green);
      box-shadow: 0 0 32px rgba(0, 255, 156, 0.25);
    }

    .verdict-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }

    .verdict-title {
      font-size: 1.4rem;
      font-weight: 800;
    }

    .fake .verdict-title { color: #ff5c85; text-shadow: 0 0 14px rgba(255, 46, 99, 0.7); }
    .real .verdict-title { color: var(--phantom-green); text-shadow: 0 0 14px rgba(0, 255, 156, 0.7); }

    .confidence-chip {
      padding: 6px 14px;
      border-radius: 999px;
      background: rgba(4, 11, 24, 0.65);
      border: 1px solid rgba(255, 255, 255, 0.14);
      font-weight: 700;
      font-size: 1.05rem;
    }

    .gauge {
      height: 12px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.08);
      margin-top: 14px;
      overflow: hidden;
    }

    .gauge-fill {
      height: 100%;
      width: 0%;
      border-radius: 999px;
      transition: width 0.85s cubic-bezier(0.22, 1, 0.36, 1);
    }

    .fake .gauge-fill {
      background: linear-gradient(90deg, #ff9900, var(--crimson-alert));
      box-shadow: 0 0 16px var(--crimson-alert);
    }

    .real .gauge-fill {
      background: linear-gradient(90deg, var(--neon-blue), var(--phantom-green));
      box-shadow: 0 0 16px var(--phantom-green);
    }

    .alert-box {
      display: none;
      margin-top: 16px;
      padding: 12px 16px;
      border-radius: 12px;
      background: rgba(255, 46, 99, 0.14);
      border: 1px solid rgba(255, 46, 99, 0.5);
      color: #ffd1dc;
      font-size: 0.9rem;
    }
  </style>
</head>
<body>
  <div id="gridLayer"></div>
  <canvas id="matrixCanvas"></canvas>
  <canvas id="meshCanvas"></canvas>
  <div id="aura"></div>

  <main class="shell" id="shell">
    <div class="top-bar">
      <div class="brand-wrap">
        <div class="laptop-rig" aria-hidden="true">
          <div class="laptop-screen">
            <div class="screen-scanline"></div>
            <div class="screen-lines">
              <div class="code-bar"></div>
              <div class="code-bar"></div>
              <div class="code-bar"></div>
              <div class="code-bar"></div>
            </div>
          </div>
          <div class="laptop-base"></div>
        </div>
        <div>
          <h1>AegisPulse AI</h1>
          <p class="tagline">Cyber laptop telemetry &amp; ML phishing interceptor</p>
        </div>
      </div>
      <div class="telemetry-pill"><span class="dot"></span>INTRUSION RADAR LIVE</div>
    </div>

    <div class="terminal-strip">
      <span class="term-prefix">root@aegis:~#</span>
      <span class="term-text" id="termLine">initializing TF-IDF vector probe &amp; DMARC heuristics...</span>
      <span class="term-cursor"></span>
    </div>

    <div class="field">
      <label for="subject">
        <span>Email Subject</span>
        <span class="hint">Header signal</span>
      </label>
      <input id="subject" type="text" placeholder="e.g., Security Notice: Confirm your wallet session" />
    </div>

    <div class="field">
      <label for="body">
        <span>Email Body</span>
        <span class="hint">Payload inspection</span>
      </label>
      <textarea id="body" placeholder="Paste the full message content to verify real vs. fake..."></textarea>
    </div>

    <div class="actions">
      <button class="btn-scan" onclick="runScan()">⚡ Pulse Scan</button>
      <button class="btn-ghost" onclick="fillPreset('fake')">Test Phish</button>
      <button class="btn-ghost" onclick="fillPreset('real')">Test Legit</button>
    </div>

    <div class="scanner-beam" id="beam">
      Injecting payload into ML pipeline &amp; checking lure entropy...
      <div class="beam-track"><div class="beam-bar"></div></div>
    </div>

    <div class="alert-box" id="alertBox"></div>

    <div class="verdict-panel" id="verdictPanel">
      <div class="verdict-head">
        <div class="verdict-title" id="verdictTitle"></div>
        <div class="confidence-chip" id="confidenceChip"></div>
      </div>
      <div class="gauge"><div class="gauge-fill" id="gaugeFill"></div></div>
      <p id="verdictSummary" style="margin-top: 12px; color: #cde7f5; font-size: 0.93rem;"></p>
    </div>
  </main>

  <script>
    const API_URL = "http://127.0.0.1:8000/predict";

    const aura = document.getElementById("aura");
    const grid = document.getElementById("gridLayer");
    const shell = document.getElementById("shell");
    const termLine = document.getElementById("termLine");
    const cursor = { x: window.innerWidth / 2, y: window.innerHeight / 2 };

    // Rotating hacking telemetry feed
    const logs = [
      "hook --smtp-headers | checking urgency n-grams [OK]",
      "hex_dump 0x7F4A: scanning credential harvest lures...",
      "model.joblib loaded -> LogisticRegression + TF-IDF ready",
      "cursor_field synced -> tracking neon intrusion vectors"
    ];
    let logIdx = 0;
    setInterval(() => {
      if (!document.getElementById("beam").style.display || document.getElementById("beam").style.display === "none") {
        logIdx = (logIdx + 1) % logs.length;
        termLine.textContent = logs[logIdx];
      }
    }, 2800);

    // Mouse motion sensing
    window.addEventListener("mousemove", (e) => {
      cursor.x = e.clientX;
      cursor.y = e.clientY;
      aura.style.left = `${e.clientX}px`;
      aura.style.top = `${e.clientY}px`;

      const nx = e.clientX / window.innerWidth - 0.5;
      const ny = e.clientY / window.innerHeight - 0.5;
      grid.style.transform = `translate3d(${-nx * 28}px, ${-ny * 28}px, 0)`;
      shell.style.transform = `perspective(1200px) rotateX(${-ny * 7}deg) rotateY(${nx * 8}deg)`;
    });

    window.addEventListener("mouseleave", () => {
      grid.style.transform = "translate3d(0, 0, 0)";
      shell.style.transform = "perspective(1200px) rotateX(0deg) rotateY(0deg)";
    });

    // Matrix / Hex code rain canvas
    const mCanvas = document.getElementById("matrixCanvas");
    const mCtx = mCanvas.getContext("2d");
    const glyphs = "01アイウエオ<>/{}#$%AegisPulse";
    const fontSize = 14;
    let columns = 0;
    let drops = [];

    function initMatrix() {
      mCanvas.width = window.innerWidth;
      mCanvas.height = window.innerHeight;
      columns = Math.floor(mCanvas.width / fontSize);
      drops = Array.from({ length: columns }, () => Math.random() * -40);
    }
    initMatrix();

    function drawMatrix() {
      mCtx.fillStyle = "rgba(4, 9, 20, 0.14)";
      mCtx.fillRect(0, 0, mCanvas.width, mCanvas.height);
      mCtx.font = `${fontSize}px Consolas, monospace`;

      for (let i = 0; i < drops.length; i++) {
        const char = glyphs[Math.floor(Math.random() * glyphs.length)];
        mCtx.fillStyle = i % 3 === 0 ? "#00d9ff" : "#00ff9c";
        mCtx.fillText(char, i * fontSize, drops[i] * fontSize);

        if (drops[i] * fontSize > mCanvas.height && Math.random() > 0.975) {
          drops[i] = 0;
        }
        drops[i] += 0.65;
      }
      requestAnimationFrame(drawMatrix);
    }
    drawMatrix();

    // Interactive particle mesh canvas
    const canvas = document.getElementById("meshCanvas");
    const ctx = canvas.getContext("2d");
    let nodes = [];

    function resizeMesh() {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    }
    resizeMesh();

    window.addEventListener("resize", () => {
      initMatrix();
      resizeMesh();
    });

    class Node {
      constructor() {
        this.x = Math.random() * canvas.width;
        this.y = Math.random() * canvas.height;
        this.vx = (Math.random() - 0.5) * 0.7;
        this.vy = (Math.random() - 0.5) * 0.7;
        this.r = Math.random() * 2.2 + 1.1;
        this.hue = Math.random() > 0.45 ? "#00ff9c" : "#00d9ff";
      }
      step() {
        this.x += this.vx;
        this.y += this.vy;
        if (this.x < 0 || this.x > canvas.width) this.vx *= -1;
        if (this.y < 0 || this.y > canvas.height) this.vy *= -1;

        const dx = cursor.x - this.x;
        const dy = cursor.y - this.y;
        const d = Math.hypot(dx, dy);
        if (d < 165) {
          this.x -= dx * 0.007;
          this.y -= dy * 0.007;
        }
      }
      draw() {
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.r, 0, Math.PI * 2);
        ctx.fillStyle = this.hue;
        ctx.shadowBlur = 12;
        ctx.shadowColor = this.hue;
        ctx.fill();
      }
    }

    for (let i = 0; i < 65; i++) nodes.push(new Node());

    function renderMesh() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      for (let i = 0; i < nodes.length; i++) {
        nodes[i].step();
        nodes[i].draw();
        for (let j = i + 1; j < nodes.length; j++) {
          const dist = Math.hypot(nodes[i].x - nodes[j].x, nodes[i].y - nodes[j].y);
          if (dist < 120) {
            ctx.beginPath();
            ctx.moveTo(nodes[i].x, nodes[i].y);
            ctx.lineTo(nodes[j].x, nodes[j].y);
            ctx.strokeStyle = `rgba(0, 217, 255, ${(1 - dist / 120) * 0.22})`;
            ctx.lineWidth = 0.85;
            ctx.shadowBlur = 0;
            ctx.stroke();
          }
        }
        const md = Math.hypot(nodes[i].x - cursor.x, nodes[i].y - cursor.y);
        if (md < 160) {
          ctx.beginPath();
          ctx.moveTo(nodes[i].x, nodes[i].y);
          ctx.lineTo(cursor.x, cursor.y);
          ctx.strokeStyle = `rgba(0, 255, 156, ${(1 - md / 160) * 0.48})`;
          ctx.lineWidth = 1.15;
          ctx.stroke();
        }
      }
      requestAnimationFrame(renderMesh);
    }
    renderMesh();

    function fillPreset(kind) {
      if (kind === "fake") {
        document.getElementById("subject").value = "URGENT: Your bank account is suspended!";
        document.getElementById("body").value =
          "Dear Customer, we detected suspicious activity. Click here immediately to verify your password and claim your refund within 24 hours or your account will be permanently locked.";
      } else {
        document.getElementById("subject").value = "Team meeting tomorrow at 10 AM";
        document.getElementById("body").value =
          "Hi everyone, just a quick reminder that our weekly project sync is tomorrow at 10:00 AM in Conference Room B. Please bring your progress notes.";
      }
    }

    async function runScan() {
      const subject = document.getElementById("subject").value.trim();
      const body = document.getElementById("body").value.trim();
      const beam = document.getElementById("beam");
      const alertBox = document.getElementById("alertBox");
      const panel = document.getElementById("verdictPanel");

      alertBox.style.display = "none";
      panel.style.display = "none";

      if (!body) {
        alertBox.textContent = "Paste the email body first so AegisPulse AI can scan it.";
        alertBox.style.display = "block";
        return;
      }

      beam.style.display = "block";
      termLine.style.color = "#00d9ff";
      termLine.textContent = "POST /predict -> extracting TF-IDF tokens & scoring phishing threat...";

      try {
        const res = await fetch(API_URL, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ subject, body })
        });
        if (!res.ok) throw new Error(`Status ${res.status}`);

        const data = await res.json();
        const isFake = data.is_phishing;
        const pct = isFake ? data.phishing_probability : data.safe_probability;

        panel.className = `verdict-panel ${isFake ? "fake" : "real"}`;
        document.getElementById("verdictTitle").textContent = isFake
          ? "🚨 FAKE / PHISHING DETECTED"
          : "✅ REAL / LEGITIMATE EMAIL";
        document.getElementById("confidenceChip").textContent = `${pct}%`;
        document.getElementById("verdictSummary").textContent = isFake
          ? `High deception risk (${data.phishing_probability}%). Avoid links, attachments, and credential prompts.`
          : `Verified safe by model telemetry (${data.safe_probability}% confidence).`;

        termLine.style.color = isFake ? "#ff5c85" : "#00ff9c";
        termLine.textContent = isFake
          ? `ALERT [PHISH ${data.phishing_probability}%] -> quarantined payload signature`
          : `CLEAR [LEGIT ${data.safe_probability}%] -> zero malicious lure markers`;

        aura.style.background = isFake
          ? "radial-gradient(circle, rgba(255,46,99,0.28) 0%, rgba(0,217,255,0.12) 45%, transparent 72%)"
          : "radial-gradient(circle, rgba(0,255,156,0.28) 0%, rgba(0,217,255,0.16) 45%, transparent 72%)";

        panel.style.display = "block";
        setTimeout(() => {
          document.getElementById("gaugeFill").style.width = `${Math.min(100, Math.max(2, pct))}%`;
        }, 60);
      } catch (err) {
        termLine.style.color = "#ff5c85";
        termLine.textContent = "ERR_CONNECTION_REFUSED -> backend offline on :8000";
        alertBox.textContent =
          "Cannot reach FastAPI at http://127.0.0.1:8000/predict. Start uvicorn main:app --reload --port 8000 first.";
        alertBox.style.display = "block";
      } finally {
        beam.style.display = "none";
      }
    }
  </script>
</body>
</html>
"""

components.html(html_code, height=900, scrolling=False)
