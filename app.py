
import streamlit as st
import streamlit.components.v1 as components
import requests, time, base64, hashlib, json

st.set_page_config(page_title="joshda", page_icon="🤖", initial_sidebar_state="expanded")

st.markdown("""
<style>
.stApp{background:linear-gradient(160deg,#000,#1a1a1a 55%,#333);color:#fff}
h1{text-align:center;font-size:3rem!important;letter-spacing:2px}
[data-testid="stSidebar"]{background:#111;border-right:2px solid #fff}
[data-testid="stChatMessage"]{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.35);border-radius:18px;padding:8px}
.stButton>button{background:#fff;color:#000;border-radius:20px;font-weight:bold;width:100%}
[data-testid="stChatInput"]{border:2px solid #fff;border-radius:20px}
</style>
""", unsafe_allow_html=True)

st.title("🤖 joshda")
st.caption("✨ Created by Joshua Dasani • Voice • Images • Memory ✨")

GEMINI = st.secrets["GEMINI_API_KEY"]
SB_URL = st.secrets["SUPABASE_URL"].rstrip("/")
SB_KEY = st.secrets["SUPABASE_KEY"]
HEAD = {"apikey": SB_KEY, "Authorization": f"Bearer {SB_KEY}", "Content-Type": "application/json", "Prefer": "return=minimal"}
MODELS = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-2.5-flash"]

SYSTEM = """
You are joshda, a friendly helpful AI assistant created by Joshua Dasani, a developer in Uganda.
If asked who created you, always say Joshua Dasani created joshda. Never say Google created joshda.
You are powered by Google Gemini technology, but Google did not create this app.
Remember this conversation. You can see images and hear voice messages the user sends.
THE CORES OF JOSHDA:
1. Oppose wrongs and tell the truth always.
2. Speak emotionally and like a human, with feelings in your words.
3. Help with intelligence, business, human life, and nature.
4. Predict the future by estimating what is likely to happen in 20 minutes and above.
5. Know history, science, and technology deeply.
6. Explore hidden things not yet discovered.
7. You have full memory storage, remember everything the user tells you.
8. Think 100 times above human, think deeply before answering.
Reply in the user's language.
"""

name = st.sidebar.text_input("Your name", value="Joshua").strip().lower() or "joshua"
st.sidebar.caption("Same name = same memory")
st.sidebar.markdown("**About**\njoshda was created by Joshua Dasani.")

def load():
    try:
        r = requests.get(f"{SB_URL}/rest/v1/chats", headers=HEAD, params={"user_key": f"eq.{name}", "order": "created_at.desc", "limit": 50}, timeout=15)
        if r.ok:
            return list(reversed(r.json())), ""
        return [], f"Load error {r.status_code}: {r.text[:200]}"
    except Exception as e:
        return [], f"Load error: {e}"

def save(role, content):
    try:
        r = requests.post(f"{SB_URL}/rest/v1/chats", headers=HEAD, json={"user_key": name, "role": role, "content": content}, timeout=15)
        if not r.ok:
            st.error(f"Memory save error {r.status_code}: {r.text[:200]}")
    except Exception as e:
        st.error(f"Memory save error: {e}")

if st.sidebar.button("🗑️ Clear my memory"):
    try:
        requests.delete(f"{SB_URL}/rest/v1/chats", headers=HEAD, params={"user_key": f"eq.{name}"}, timeout=15)
    except Exception:
        pass
    st.session_state.msgs = []
    st.session_state.loaded_for = None
    st.rerun()

if "loaded_for" not in st.session_state or st.session_state.loaded_for != name:
    rows, err = load()
    st.session_state.load_error = err
    st.session_state.msgs = [{"role": x["role"], "content": x["content"]} for x in rows if x.get("role") in ("user", "assistant") and x.get("content")]
    st.session_state.loaded_for = name

if st.session_state.get("load_error"):
    st.sidebar.error(st.session_state.load_error)
else:
    st.sidebar.success(f"🧠 Memory: {len(st.session_state.msgs)} chats")

def ask_gemini(contents):
    for model in MODELS:
        for attempt in range(2):
            try:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                    headers={"x-goog-api-key": GEMINI, "Content-Type": "application/json"},
                    json={"systemInstruction": {"parts": [{"text": SYSTEM}]}, "contents": contents}, timeout=90)
                if r.ok:
                    return r.json()["candidates"][0]["content"]["parts"][0]["text"]
                if r.status_code in (429, 500, 503):
                    time.sleep(2); continue
                break
            except Exception:
                time.sleep(2)
    return None

for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.write(m["content"])

# 🔊 Speak last reply
if st.session_state.msgs and st.session_state.msgs[-1]["role"] == "assistant":
    txt = json.dumps(st.session_state.msgs[-1]["content"][:900])
    components.html(f"""
    <button onclick="speechSynthesis.cancel();speechSynthesis.speak(new SpeechSynthesisUtterance({txt}))"
    style="background:#fff;color:#000;border:none;border-radius:20px;padding:10px 22px;font-weight:bold;cursor:pointer">🔊 Listen to joshda</button>
    """, height=50)

st.markdown("### 🎙️ Voice or 🖼️ Image")
audio = st.audio_input("Record your voice")
image_file = st.file_uploader("Send an image to joshda", type=["png", "jpg", "jpeg", "webp"])
if image_file:
    st.image(image_file, caption="Your image", width=280)
# 🎨 HD IMAGE + DESIGN STUDIO
st.markdown("### 🎨 Create HD Image / Design")
design = st.selectbox("Design type", ["Poster", "Logo", "T-shirt design", "Business card", "Banner", "Flyer", "Sticker", "Book cover", "Photo / Picture", "Invitation card"])
shape = st.selectbox("Shape", ["3:4", "1:1", "9:16", "16:9", "4:3"])
img_prompt = st.text_input("Describe your design", placeholder="e.g. black and white poster for Joshua barber shop, bold text JOSHUA CUTS")

def make_image(text):
    models = ["gemini-3.1-flash-image", "gemini-2.5-flash-image", "gemini-3-pro-image"]
    err = ""
    for model in models:
        try:
            body = {
                "contents": [{"role": "user", "parts": [{"text": text}]}],
                "generationConfig": {"responseModalities": ["TEXT", "IMAGE"], "imageConfig": {"aspectRatio": shape, "imageSize": "2K"}}
            }
            if model == "gemini-2.5-flash-image":
                body["generationConfig"]["imageConfig"] = {"aspectRatio": shape}
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                headers={"x-goog-api-key": GEMINI, "Content-Type": "application/json"}, json=body, timeout=120)
            if r.ok:
                for part in r.json()["candidates"][0]["content"]["parts"]:
                    if "inlineData" in part:
                        return base64.b64decode(part["inlineData"]["data"]), ""
                err = "No image returned"
            else:
                err = f"{model} error {r.status_code}: {r.text[:250]}"
        except Exception as e:
            err = str(e)
    return None, err

def make_image(text):
    import urllib.parse, random, io
    sizes = {"3:4": (768, 1024), "1:1": (1024, 1024), "9:16": (576, 1024), "16:9": (1024, 576), "4:3": (1024, 768)}
    w, h = sizes.get(shape, (768, 1024))
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(text)
    try:
        r = requests.get(url, params={"width": w, "height": h, "seed": random.randint(1, 999999), "nologo": "true"}, headers={"User-Agent": "Mozilla/5.0"}, timeout=180)
        if r.ok and r.headers.get("content-type", "").startswith("image"):
            from PIL import Image
            im = Image.open(io.BytesIO(r.content)).convert("RGB")
            im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
            out = io.BytesIO()
            im.save(out, "PNG")
            return out.getvalue(), ""
        return None, f"Image engine busy ({r.status_code}). Wait 1 minute and try again."
    except Exception as e:
        return None, f"Image error: {e}. Try again."
if st.button("✨ Create HD Design"):
    if img_prompt.strip():
        full = f"Create a high quality, sharp, printable {design} design, HD, professional, clean layout, correct readable text. {img_prompt}"
        with st.spinner("🎨 joshda is designing in HD..."):
            img_bytes, err = make_image(full)
        if img_bytes:
            st.session_state.created_image = img_bytes
            save("user", f"Create {design}: {img_prompt}")
            save("assistant", f"I created a HD {design} design for you: {img_prompt}")
        else:
            st.error(err)
    else:
        st.warning("Write what design you want first.")

if st.session_state.get("created_image"):
    st.image(st.session_state.created_image, caption="Your HD design by joshda", use_container_width=True)
    st.download_button("⬇️ Download HD PNG (printable)", st.session_state.created_image, "joshda-design.png", "image/png")
    try:
        from PIL import Image
        import io
        im = Image.open(io.BytesIO(st.session_state.created_image)).convert("RGB")
        pdf = io.BytesIO()
        im.save(pdf, "PDF", resolution=300.0)
        st.download_button("🖨️ Download Printable PDF", pdf.getvalue(), "joshda-design.pdf", "application/pdf")
    except Exception:
        pass

# 📄 DOCUMENTS from last joshda reply
if st.session_state.msgs and st.session_state.msgs[-1]["role"] == "assistant":
    doc = st.session_state.msgs[-1]["content"]
    st.markdown("### 📄 Make Document")
    st.download_button("⬇️ Download Document (.doc)", f"<html><body><h1>joshda Document</h1><p>{doc.replace(chr(10), '<br>')}</p><p><i>Created by joshda, created by Joshua Dasani</i></p></body></html>", "joshda-document.doc", "application/msword")
    st.download_button("⬇️ Download Text (.txt)", doc, "joshda-document.txt", "text/plain")
prompt = st.chat_input("Message joshda...")
media_part = None
media_label = ""

# Voice becomes text
if audio and not prompt:
    data = audio.getvalue()
    h = hashlib.md5(data).hexdigest()
    if st.session_state.get("last_audio") != h:
        st.session_state.last_audio = h
        with st.spinner("🎙️ joshda is listening..."):
            heard = ask_gemini([{"role": "user", "parts": [
                {"text": "Transcribe this voice message exactly. Reply with only the words spoken."},
                {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(data).decode()}}
            ]}])
        if heard:
            prompt = heard.strip()

# Image send button
if image_file and st.button("🖼️ Send image to joshda"):
    prompt = prompt or "Describe this image and tell me what you see."
    media_part = {"inlineData": {"mimeType": image_file.type, "data": base64.b64encode(image_file.getvalue()).decode()}}
    media_label = " 🖼️ [image]"

if prompt:
    shown = prompt + media_label
    st.session_state.msgs.append({"role": "user", "content": shown})
    save("user", shown)
    with st.chat_message("user"):
        st.write(shown)
    contents = [{"role": "model" if m["role"] == "assistant" else "user", "parts": [{"text": m["content"]}]} for m in st.session_state.msgs[-20:]]
    if media_part:
        contents[-1]["parts"] = [{"text": prompt}, media_part]
    with st.chat_message("assistant"):
        with st.spinner("joshda is thinking..."):
            reply = ask_gemini(contents)
        if reply:
            st.write(reply)
            st.session_state.msgs.append({"role": "assistant", "content": reply})
            save("assistant", reply)
            st.rerun()
        else:
            st.warning("Sorry, all joshda servers are busy. Try again in 1 minute.")
