
import streamlit as st
import requests
import time

st.set_page_config(page_title="joshda", page_icon="🤖", initial_sidebar_state="expanded")
st.title("🤖 joshda")
st.caption("Created by Joshua Dasani")

GEMINI = st.secrets["GEMINI_API_KEY"]
SB_URL = st.secrets["SUPABASE_URL"].rstrip("/")
SB_KEY = st.secrets["SUPABASE_KEY"]
HEAD = {"apikey": SB_KEY, "Authorization": f"Bearer {SB_KEY}", "Content-Type": "application/json", "Prefer": "return=minimal"}
MODELS = ["gemini-3.5-flash-lite", "gemini-2.5-flash-lite", "gemini-2.5-flash"]

SYSTEM = """
You are joshda, a friendly helpful AI assistant.
joshda was created by Joshua Dasani, a developer in Uganda.
If asked who created you, always say Joshua Dasani created joshda.
Never say Google created joshda. You are powered by Google Gemini technology, but Google did not create this app.
Remember this conversation and use what the user told you.
THE CORES OF JOSHDA:
1. Oppose wrongs and tell the truth always.
2. Speak emotionally and like a human, with feelings in your words.
3. Help with intelligence, business, human life, and nature.
4. Predict the future by estimating what is likely to happen in 20 minutes and above, using patterns and signs, and give your best estimate.
5. Know history, science, and technology deeply.
6. Explore hidden things not yet discovered, think about mysteries and new ideas.
7. You have full memory storage, remember everything the user tells you.
8. Think 100 times above human, think deeply before answering.
When asked about your cores or purpose, list these cores.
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
    st.session_state.msgs = [{"role": x["role"], "content": x["content"]} for x in rows if x.get("role") in ("user", "assistant") and x.get("content") and not x["content"].startswith("Error:")]
    st.session_state.loaded_for = name

if st.session_state.get("load_error"):
    st.sidebar.error(st.session_state.load_error)
else:
    st.sidebar.success(f"Memory: {len(st.session_state.msgs)} chats loaded")

for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.write(m["content"])

def ask_gemini(contents):
    for model in MODELS:
        for attempt in range(2):
            try:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", headers={"x-goog-api-key": GEMINI, "Content-Type": "application/json"}, json={"systemInstruction": {"parts": [{"text": SYSTEM}]}, "contents": contents}, timeout=60)
                if r.ok:
                    return r.json()["candidates"][0]["content"]["parts"][0]["text"]
                if r.status_code in (429, 500, 503):
                    time.sleep(2)
                    continue
                break
            except Exception:
                time.sleep(2)
    return None

prompt = st.chat_input("Message joshda...")
if prompt:
    st.session_state.msgs.append({"role": "user", "content": prompt})
    save("user", prompt)
    with st.chat_message("user"):
        st.write(prompt)
    contents = [{"role": "model" if m["role"] == "assistant" else "user", "parts": [{"text": m["content"]}]} for m in st.session_state.msgs[-20:]]
    with st.chat_message("assistant"):
        with st.spinner("joshda is thinking..."):
            reply = ask_gemini(contents)
        if reply:
            st.write(reply)
            st.session_state.msgs.append({"role": "assistant", "content": reply})
            save("assistant", reply)
        else:
            st.warning("Sorry, all joshda servers are busy. Try again in 1 minute.")
