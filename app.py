import json
from datetime import datetime, timedelta, timezone

import streamlit as st

# ---------- EDIT YOUR WORDS HERE ----------
NAME = "Muthe"
FROM = "Ammu"

QUESTS = [
    ["🗺️", "No full map needed",
     "You don't have to figure out your whole future tonight. Just find the next step."],
    ["🧪", "Try a side quest",
     "Confused between paths? Test one small thing for a month. Trying teaches more than worrying."],
    ["🤝", "Multiplayer mode",
     "Ask people who are already on the path. And I'm in your team."],
]

FINAL_MESSAGE = (
    "Happy New Year, Muthe! 2026 may not have gone how you wanted, "
    "and it's okay to still be figuring things out. "
    "I hope 2027 brings you clarity, courage and lots of small wins. "
    "Go at your own pace. I'm cheering for you."
)
# 1 Jan 2027, 00:00 India / Sri Lanka time (UTC+5:30)
UNLOCK_AT = datetime(2027, 1, 1, tzinfo=timezone(timedelta(hours=5, minutes=30)))
# ------------------------------------------

PAGE = """
<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Nunito:wght@600;800&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { height: 640px; overflow: hidden; border-radius: 20px; color: #fff;
         font-family: Nunito, sans-serif;
         background: linear-gradient(#14123a, #3b1f6b 60%, #7a2f7f); }
  canvas { position: absolute; inset: 0; pointer-events: none; z-index: 2; }
  #screen { position: relative; z-index: 1; height: 100%; padding: 24px;
            display: flex; flex-direction: column; align-items: center;
            justify-content: center; gap: 18px; text-align: center; }
  h1 { font: 20px/1.7 'Press Start 2P', monospace; color: #ffe66d;
       text-shadow: 3px 3px #ff5d8f; }
  p { font-size: 17px; line-height: 1.55; max-width: 420px; }
  .big { font-size: 90px; animation: bounce 1.2s infinite ease-in-out; user-select: none; }
  .hit { animation: shake .25s; }
  button { font: 12px 'Press Start 2P', monospace; padding: 16px 20px; border: 0;
           border-radius: 12px; background: #5ef2c2; color: #14123a; cursor: pointer;
           box-shadow: 0 6px #23a883; }
  button:active { transform: translateY(4px); box-shadow: 0 2px #23a883; }
  .bar { width: 240px; height: 18px; border: 3px solid #fff; border-radius: 10px; overflow: hidden; }
  .bar div { height: 100%; background: #ff5d8f; transition: width .3s; }
  .card { background: #ffffff1f; border: 3px solid #ffe66d; border-radius: 16px;
          padding: 18px; max-width: 440px; animation: pop .4s; }
  @keyframes bounce { 50% { transform: translateY(-14px); } }
  @keyframes shake { 25% { transform: translateX(-14px) rotate(-10deg); }
                     75% { transform: translateX(14px) rotate(10deg); } }
  @keyframes pop { from { transform: scale(.6); opacity: 0; } }
</style>
</head>
<body>
<canvas id="sky"></canvas>
<div id="screen"></div>
<script>
const D = __DATA__;
const screen = document.getElementById('screen');
const show = html => screen.innerHTML = html;

function start() {
  show(`<div class="big">🎮</div><h1>PLAYER<br>${D.name.toUpperCase()}</h1>
        <p>Level 2026 complete. You survived it!</p>
        <button onclick="boss()">PRESS START</button>`);
}

let hp;
function boss() {
  hp = 5;
  show(`<h1>BOSS FIGHT</h1><p>The Overthinking Monster appears!</p>
        <div class="big" id="monster">👾</div>
        <div class="bar"><div id="hp" style="width:100%"></div></div>
        <button onclick="attack()">⚔️ ATTACK</button>`);
}
function attack() {
  if (hp <= 0) return;
  hp--;
  document.getElementById('hp').style.width = hp * 20 + '%';
  const m = document.getElementById('monster');
  m.classList.remove('hit'); void m.offsetWidth; m.classList.add('hit');
  burst(innerWidth / 2, innerHeight / 2, 18);
  if (hp === 0) setTimeout(() => quest(0), 700);
}

function quest(i) {
  const [icon, title, text] = D.quests[i];
  const last = i === D.quests.length - 1;
  show(`<p>Power-up ${i + 1} of ${D.quests.length}</p>
        <div class="card"><div class="big">${icon}</div><h1>${title}</h1><br><p>${text}</p></div>
        <button onclick="${last ? 'finale()' : `quest(${i + 1})`}">${last ? 'UNLOCK 2027' : 'COLLECT'}</button>`);
}

let party;
function finale() {
  show(`<div class="big">🏆</div><h1>LEVEL 2027<br>UNLOCKED</h1>
        <div class="card"><p>${D.message}</p><br><p>With love, <b>${D.from}</b> 💖</p></div>
        <button onclick="clearInterval(party); start()">PLAY AGAIN</button>`);
  clearInterval(party);
  party = setInterval(() => burst(Math.random() * innerWidth, Math.random() * innerHeight * .6, 45), 600);
}

// twinkling stars and fireworks
const c = document.getElementById('sky'), x = c.getContext('2d');
let sparks = [], stars = [];
function size() {
  c.width = innerWidth; c.height = innerHeight;
  stars = Array.from({length: 70}, () => [Math.random() * c.width, Math.random() * c.height, Math.random() * 6]);
}
function burst(px, py, n) {
  const color = `hsl(${Math.random() * 360} 100% 70%)`;
  for (let i = 0; i < n; i++) {
    const a = Math.random() * 6.28, s = 1 + Math.random() * 4;
    sparks.push({x: px, y: py, dx: Math.cos(a) * s, dy: Math.sin(a) * s, life: 60, color});
  }
}
function draw(t) {
  x.clearRect(0, 0, c.width, c.height);
  stars.forEach(([sx, sy, p]) => {
    x.globalAlpha = .25 + .25 * Math.sin(t / 500 + p);
    x.fillStyle = '#fff'; x.fillRect(sx, sy, 3, 3);
  });
  sparks = sparks.filter(s => s.life-- > 0);
  sparks.forEach(s => {
    s.x += s.dx; s.y += s.dy; s.dy += .05;
    x.globalAlpha = s.life / 60; x.fillStyle = s.color; x.fillRect(s.x, s.y, 4, 4);
  });
  requestAnimationFrame(draw);
}
addEventListener('resize', size);
size(); start(); requestAnimationFrame(draw);
</script>
</body>
</html>
"""

st.set_page_config(page_title=f"Happy New Year, {NAME}!", page_icon="🎮")
st.markdown(
    "<style>header, footer {visibility: hidden;} .block-container {padding: 1rem;}</style>",
    unsafe_allow_html=True,
)



@st.fragment(run_every=1)
def countdown():
    left = (UNLOCK_AT - datetime.now(timezone.utc)).total_seconds()
    if left <= 0:
        st.rerun()  # reload the whole page and open the game
    minutes, seconds = divmod(int(left), 60)
    hours, minutes = divmod(minutes, 60)
    st.markdown(
        "<div style='text-align:center; padding:80px 10px'>"
        "<div style='font-size:80px'>🔒</div>"
        f"<h2>{NAME}, your level unlocks in</h2>"
        f"<h1 style='font-family:monospace'>{hours:02}:{minutes:02}:{seconds:02}</h1>"
        "<p>Come back at midnight 🎆</p></div>",
        unsafe_allow_html=True,
    )


if datetime.now(timezone.utc) < UNLOCK_AT:
    countdown()
    st.stop()

data = json.dumps(
    {"name": NAME, "from": FROM, "quests": QUESTS, "message": FINAL_MESSAGE}
)
st.iframe(PAGE.replace("__DATA__", data), height=650)