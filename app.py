import io
import random

import streamlit as st
import torch
from PIL import Image

st.set_page_config(page_title="Helmet Detector", page_icon="🪖", layout="wide")
BACKGROUND_CSS = """<style>
.stApp {background: linear-gradient(180deg,#050816 0%,#17103a 55%,#3a1450 100%); isolation: isolate;}
[data-testid="stHeader"] {background: transparent;}
[data-testid="stSidebar"] {background: rgba(12,14,34,.85);}
.scene {position: fixed; inset: 0; z-index: -1; overflow: hidden; pointer-events: none;}
.star {position: absolute; width: 3px; height: 3px; border-radius: 50%; background: #fff; animation: twinkle 3s infinite;}
.float {position: absolute; bottom: -60px; font-size: 34px; opacity: .35; animation: rise linear infinite;}
.city {position: absolute; bottom: 22vh; left: 0; width: 200%; height: 18vh; display: flex; align-items: flex-end; animation: slide 40s linear infinite;}
.city i {flex: 1; margin: 0 3px; background: repeating-linear-gradient(0deg,#0b0d22 0 9px,#ffcc5566 9px 12px);}
.road {position: absolute; bottom: 0; width: 100%; height: 22vh; background: #0a0a12; border-top: 3px solid #ff2fb3; box-shadow: 0 -6px 25px #ff2fb388;}
.lane {position: absolute; top: 48%; width: 100%; height: 6px; background: repeating-linear-gradient(90deg,#ffb000 0 60px,transparent 60px 120px); animation: drive .6s linear infinite;}
.bike {animation: ride 9s linear infinite;}
h1 {text-align: center; font-size: 3.5rem !important; background: linear-gradient(90deg,#ffb000,#ff2fb3,#38e1ff,#ffb000); background-size: 300%; -webkit-background-clip: text; -webkit-text-fill-color: transparent; animation: shine 6s linear infinite;}
h4 {text-align: center;}
[data-testid="stMetric"], [data-testid="stFileUploaderDropzone"], [data-testid="stImage"] img {background: rgba(255,255,255,.08); border: 1px solid #38e1ff66; border-radius: 16px; box-shadow: 0 0 20px #38e1ff33; backdrop-filter: blur(8px);}
@keyframes twinkle {50% {opacity: .15;}}
@keyframes rise {to {transform: translateY(-110vh) rotate(360deg);}}
@keyframes slide {to {transform: translateX(-50%);}}
@keyframes drive {to {background-position: -120px 0;}}
@keyframes ride {from {left: 110%;} to {left: -15%;}}
@keyframes shine {to {background-position: 300%;}}
.moon {position: absolute; top: 9vh; right: 8%; width: 80px; height: 80px; border-radius: 50%; background: radial-gradient(circle at 35% 35%,#fffdf0,#d9d4b8); box-shadow: 0 0 30px 10px #fff6c055, 0 0 90px 40px #fff6c022;}
.shoot {position: absolute; width: 120px; height: 2px; background: linear-gradient(90deg,transparent,#fff); opacity: 0; animation: shoot 7s ease-in infinite;}
.aurora {position: absolute; top: -5vh; left: 15%; width: 70%; height: 35vh; border-radius: 50%; background: linear-gradient(90deg,#38e1ff,#2ee59d,#ff2fb3); filter: blur(70px); opacity: .22; animation: pulse 6s ease-in-out infinite;}
.city.far {bottom: 27vh; height: 24vh; opacity: .35; animation-duration: 90s;}
.city i {position: relative;}
.city:not(.far) i::after {content: ""; position: absolute; top: 12px; left: 25%; width: 7px; height: 7px; background: #fff2a8; box-shadow: 16px 24px #38e1ff, 0 48px #ff9fdc; animation: blink 3s steps(1) infinite;}
.city:not(.far) i:nth-child(3n)::after {animation-delay: -1.2s;}
.city:not(.far) i:nth-child(4n)::after {animation-delay: -2.1s;}
.lamp {position: absolute; bottom: 22vh; width: 4px; height: 13vh; background: #555a7a; animation: pass 8s linear infinite;}
.lamp::after {content: ""; position: absolute; top: -5px; left: -6px; width: 16px; height: 9px; border-radius: 8px; background: #ffe9a0; box-shadow: 0 6px 30px 14px #ffd86655;}
.vehicle {position: absolute; font-size: 60px; line-height: 1;}
.vehicle::before, .vehicle::after {content: ""; position: absolute; top: 55%; height: 12px; border-radius: 50%;}
.vehicle::before {right: 95%; width: 90px; background: linear-gradient(270deg,#fff6b0cc,transparent);}
.vehicle::after {left: 92%; width: 45px; background: linear-gradient(90deg,#ff2b2bcc,transparent);}
.bike {bottom: 9vh; font-size: 60px;}
.car {bottom: 2vh; left: 110%; animation: ride 6s linear -3s infinite;}
[data-testid="stColumn"]:nth-of-type(2) [data-testid="stImage"] {position: relative; overflow: hidden;}
[data-testid="stColumn"]:nth-of-type(2) [data-testid="stImage"]::after {content: ""; position: absolute; left: 0; top: 0; width: 100%; height: 3px; background: #38e1ff; box-shadow: 0 0 18px 6px #38e1ff99; pointer-events: none; animation: scan 2.5s ease-in-out infinite alternate;}
@keyframes shoot {0% {transform: translate(0,0) rotate(20deg); opacity: 0;} 3% {opacity: 1;} 14%,100% {transform: translate(420px,155px) rotate(20deg); opacity: 0;}}
@keyframes pulse {50% {opacity: .42; transform: scale(1.15);}}
@keyframes blink {50% {opacity: .1;}}
@keyframes pass {from {left: 105%;} to {left: -10%;}}
@keyframes scan {to {top: calc(100% - 3px);}}
@media (max-width: 640px) {h1 {font-size: 2.2rem !important;} .moon {width: 48px; height: 48px;} .vehicle {font-size: 40px;}}
.planet {position: absolute; top: 14vh; left: 8%; width: 46px; height: 46px; border-radius: 50%; background: radial-gradient(circle at 30% 30%,#ffb38a,#8a3fd1); animation: bob 7s ease-in-out infinite;}
.planet::after {content: ""; position: absolute; left: -18px; top: 17px; width: 82px; height: 12px; border: 2px solid #ffd9a0aa; border-radius: 50%; transform: rotate(-18deg);}
.cloud {position: absolute; width: 190px; height: 36px; border-radius: 40px; background: #b9c4ff22; filter: blur(8px); animation: cross 45s linear infinite;}
.drone {position: absolute; top: 24vh; width: 54px; height: 14px; border-radius: 10px; background: #8d97c9; animation: cross 18s linear infinite;}
.drone::before {content: ""; position: absolute; top: -6px; left: -16px; width: 86px; height: 4px; background: repeating-linear-gradient(90deg,#38e1ff 0 24px,transparent 24px 62px); animation: blink .2s steps(1) infinite;}
.drone::after {content: ""; position: absolute; top: 14px; left: -48px; width: 150px; height: 38vh; background: linear-gradient(#38e1ff55,transparent); clip-path: polygon(47% 0,53% 0,100% 100%,0 100%);}
.firework {position: absolute; width: 6px; height: 6px; border-radius: 50%; color: #ff2fb3; background: currentColor; box-shadow: 40px 0,-40px 0,0 40px,0 -40px,28px 28px,-28px -28px,28px -28px,-28px 28px; opacity: 0; animation: burst 4s ease-out infinite;}
.bridge {position: absolute; top: calc(9vh + 29px); width: 100%; height: 4px; background: #38e1ff55; box-shadow: 0 0 12px #38e1ff;}
.train {position: absolute; top: 9vh; width: 260px; height: 24px; border-radius: 6px 18px 3px 3px; background: repeating-linear-gradient(90deg,#fff2a8 0 16px,#3b3f78 16px 28px); border-top: 5px solid #ff2fb3; animation: cross 14s linear infinite;}
.billboard {position: absolute; bottom: 30vh; right: 4%; padding: 8px 14px; border: 3px solid #2ee59d; border-radius: 8px; color: #2ee59d; font: bold 18px sans-serif; background: #07101ccc; text-shadow: 0 0 10px #2ee59d; box-shadow: 0 0 18px #2ee59d88; animation: flicker 3s infinite;}
.radar {position: absolute; bottom: 31vh; left: 3%; width: 90px; height: 90px; border-radius: 50%; border: 2px solid #2ee59d88; background: conic-gradient(#2ee59d99,transparent 90deg,transparent); animation: spin 3s linear infinite;}
.signal {position: absolute; bottom: 22vh; left: 20%; width: 18px; height: 50px; border-radius: 6px; background: #1a1d33;}
.signal::after {content: ""; position: absolute; left: 4px; top: 5px; width: 10px; height: 10px; border-radius: 50%; background: #ff3b3b; box-shadow: 0 0 12px 3px #ff3b3b; animation: signal 6s steps(1) infinite;}
.target {position: absolute; left: -14px; top: -18px; width: 92px; height: 88px; border: 2px dashed #2ee59d; animation: lock 1.2s ease-in-out infinite;}
.target::after {content: "AI SCAN"; position: absolute; top: -17px; left: -2px; padding: 1px 5px; background: #2ee59d; color: #06210f; font: bold 11px sans-serif;}
@keyframes cross {from {left: -300px;} to {left: 110%;}}
@keyframes bob {50% {transform: translateY(16px);}}
@keyframes burst {0%,40% {transform: scale(.1); opacity: 0;} 45% {opacity: 1;} 80%,100% {transform: scale(1.6); opacity: 0;}}
@keyframes flicker {48%,52% {opacity: 1;} 50% {opacity: .35;}}
@keyframes spin {to {transform: rotate(360deg);}}
@keyframes signal {33% {top: 20px; background: #ffb000; box-shadow: 0 0 12px 3px #ffb000;} 66% {top: 35px; background: #2ee59d; box-shadow: 0 0 12px 3px #2ee59d;}}
@keyframes lock {50% {transform: scale(1.12);}}
@media (max-width: 640px) {.billboard, .radar, .planet {display: none;}}
@media (prefers-reduced-motion: reduce) {.scene *, .scene *::before, .scene *::after, h1, [data-testid="stImage"]::after {animation: none !important;}}
</style>"""


def add_background():
    rng = random.Random(7)
    stars = "".join(
        f'<span class="star" style="left:{rng.randint(0, 100)}%;top:{rng.randint(0, 55)}%;animation-delay:{rng.random() * 3:.1f}s"></span>'
        for _ in range(70))
    helmets = "".join(
        f'<span class="float" style="left:{x}%;animation-duration:{rng.randint(14, 28)}s;animation-delay:-{rng.randint(0, 20)}s">🪖</span>'
        for x in (4, 14, 27, 71, 84, 93))
    heights = [rng.randint(30, 100) for _ in range(24)]
    city = "".join(f'<i style="height:{h}%"></i>' for h in heights * 2)
    shooting = "".join(
        f'<span class="shoot" style="top:{top}%;left:{left}%;animation-delay:{delay}s"></span>'
        for top, left, delay in ((8, 10, 1), (20, 45, 4), (5, 65, 6)))
    far_city = "".join(f'<i style="height:{h}%"></i>' for h in heights[::-1] * 2)
    lamps = "".join(f'<span class="lamp" style="animation-delay:-{d}s"></span>' for d in (0, 2.7, 5.4))
    extras = ('<div class="planet"></div>'
              '<span class="cloud" style="top:12%"></span><span class="cloud" style="top:30%;animation-delay:-22s"></span>'
              '<span class="firework" style="top:22%;left:20%"></span>'
              '<span class="firework" style="top:30%;left:80%;color:#38e1ff;animation-delay:1.4s"></span>'
              '<span class="firework" style="top:10%;left:66%;color:#ffb000;animation-delay:2.7s"></span>'
              '<div class="drone"></div>')
    street = ('<div class="bridge"></div><div class="train"></div><div class="radar"></div>'
              '<div class="billboard">🪖 RIDE SAFE</div><div class="signal"></div>')
    scene = (f'<div class="scene"><div class="aurora"></div>{stars}{shooting}<div class="moon"></div>{helmets}{extras}'
             f'<div class="city far">{far_city}</div><div class="city">{city}</div>{street}'
             f'<div class="road"><div class="lane"></div></div>{lamps}'
             '<div class="vehicle bike">🏍️<span class="target"></span></div><div class="vehicle car">🚗</div></div>')
    st.markdown(BACKGROUND_CSS + scene, unsafe_allow_html=True)


add_background()


@st.cache_resource
def load_model():
    return torch.hub.load(".", "custom", path="best.pt", source="local")


with st.sidebar:
    st.header("⚙️ Settings")
    confidence = st.slider("Minimum confidence", 0.10, 0.90, 0.25, 0.05)
    st.divider()
    st.subheader("About")
    st.write("YOLOv5s trained on a custom helmet dataset.")
    st.caption("A learning project. It can make mistakes.")
    st.caption("Based on Ultralytics YOLOv5 (AGPL-3.0). Dataset: Helmet detection by Zeeshan, CC BY 4.0.")

st.title("🪖 Helmet Detector")
st.markdown("#### Check riders for helmets in seconds")

upload_tab, camera_tab = st.tabs(["📁 Upload photo", "📷 Use camera"])
with upload_tab:
    uploaded = st.file_uploader("Choose a JPG or PNG", type=["jpg", "jpeg", "png"])
with camera_tab:
    captured = None
    if st.toggle("Turn on camera"):
        captured = st.camera_input("Take a photo")

file = captured or uploaded

if not file:
    st.info("Upload or take a photo to begin.")
    st.stop()

image = Image.open(file).convert("RGB")

with st.spinner("Detecting..."):
    model = load_model()
    model.conf = confidence
    results = model(image)
    names = results.pandas().xyxy[0]["name"].tolist()
    output = Image.fromarray(results.render()[0])

safe = names.count("With Helmet")
unsafe = names.count("Without Helmet")

col1, col2, col3 = st.columns(3)
col1.metric("Heads detected", len(names), border=True)
col2.metric("✅ With helmet", safe, border=True)
col3.metric("⚠️ Without helmet", unsafe, border=True)

if unsafe:
    st.error(f"{unsafe} detection(s) without a helmet.")
elif safe:
    st.success("All detected heads have helmets.")
else:
    st.warning("No heads detected. Try a clearer photo or lower the confidence.")

left, right = st.columns(2)
left.subheader("Original")
left.image(image, width="stretch")
right.subheader("Result")
right.image(output, width="stretch")

buffer = io.BytesIO()
output.save(buffer, format="PNG")
st.download_button("⬇️ Download result", buffer.getvalue(), "result.png", "image/png")