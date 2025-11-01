import streamlit as st
from PIL import Image
import io, base64
import streamlit.components.v1 as components

st.set_page_config(page_title="Spinner", page_icon="🌀", layout="wide")

# --- Allow spinner to overflow ---
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at center, #00c9a7, #00695c);
    font-family: 'Poppins', sans-serif;
    overflow: visible !important;
}
.main {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 95vh;
    overflow: visible;
    flex-direction: column;
}
#spinner {
    width: 320px;
    height: 320px;
    cursor: pointer;
    user-select: none;
    transform-origin: center center;
    filter: drop-shadow(0 0 12px rgba(0,0,0,0.4));
    overflow: visible;
}
.speed-bar {
    width: 300px;
    height: 10px;
    background-color: rgba(255,255,255,0.25);
    border-radius: 10px;
    margin-top: 20px;
}
.speed-fill {
    height: 10px;
    width: 0;
    background: linear-gradient(90deg, #00e5ff, #76ff03);
    border-radius: 10px;
    box-shadow: 0 0 15px #00e5ff;
    transition: width 0.1s ease-out;
}
.footer {
    font-size: 1em;
    color: white;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)

# --- Load spinner image ---
spinner_img = Image.open("spinner.png")
buf = io.BytesIO()
spinner_img.save(buf, format="PNG")
img_b64 = base64.b64encode(buf.getvalue()).decode()

# --- HTML with JavaScript animation ---
html_code = f"""
<div class="main">
  <img id="spinner" src="data:image/png;base64,{img_b64}" alt="spinner">
  <div class="speed-bar"><div id="speed-fill" class="speed-fill"></div></div>
  <div class="footer">Click or tap to spin — faster flick = faster spin ⚡</div>
</div>

<script>
let speed = 0;
let angle = 0;
let spinning = false;
let lastTime = null;
const spinner = document.getElementById("spinner");
const fill = document.getElementById("speed-fill");
const friction = 0.992;
const boost = 1.5;
const maxSpeed = 45;

function animate(timestamp) {{
    if (!lastTime) lastTime = timestamp;
    const delta = timestamp - lastTime;
    lastTime = timestamp;
    angle += speed * delta * 0.1;
    spinner.style.transform = `rotate(${{angle}}deg)`;
    speed *= friction;
    fill.style.width = Math.min(speed * 7, 300) + "px";
    if (speed > 0.02) {{
        requestAnimationFrame(animate);
    }} else {{
        speed = 0;
        fill.style.width = "0";
        spinning = false;
    }}
}}

function spinUp() {{
    speed = Math.min(speed + boost, maxSpeed);
    if (!spinning) {{
        spinning = true;
        requestAnimationFrame(animate);
    }}
}}

spinner.addEventListener("mousedown", spinUp);
spinner.addEventListener("touchstart", (e) => {{
    e.preventDefault();
    spinUp();
}});
</script>
"""

components.html(html_code, height=800, scrolling=True)
