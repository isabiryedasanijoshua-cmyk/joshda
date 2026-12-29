
import streamlit as st
import requests

st.title("joshda")

GEMINI = st.secrets["GEMINI_API_KEY"]
SB_URL = st.secrets["SUPABASE_URL"]
SB_KEY = st.secrets["SUPABASE_KEY"]
HEAD = {"apikey": SB_KEY, "Content-Type": "application/json", "Prefer": "return=minimal"}

name = st.sidebar.text_input("Your name", value="Joshua").strip().lower() or "joshua"

def load():
    r = requests.get(f"{SB_URL}/rest/v1/chats", headers=HEAD, params={"user_key": f"eq.{name}", "order": "created_at.asc", "limit": 50})
    return r.json() if r.ok else []

def save(role, content):
    requests.post(f"{SB_URL}/rest/v1/chats", headers=HEAD, json={"user_key": name, "role": role, "content": content})

if "loaded_for" not in st.session_state or st.session_state.loaded_for != name:
    st.session_state.msgs = [{"role": x["role"], "content": x["content"]} for x in load()]
    st.session_state.loaded_for = name

for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.write(m["content"])

prompt = st.chat_input("Message joshda...")
if prompt:
    st.session_state.msgs.append({"role": "user", "content": prompt})
    save("user", prompt)
    with st.chat_message("user"):
        st.write(prompt)

    contents = [{"role": "model" if m["role"] == "assistant" else "user", "parts": [{"text": m["content"]}]} for m in st.session_state.msgs[-20:]]
    r = requests.post(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",
        headers={"x-goog-api-key": GEMINI, "Content-Type": "application/json"},
        json={"systemInstruction": {"parts": [{"text": "You are joshda, a friendly helpful assistant. Remember this conversation."}]}, "contents": contents},
    )
    reply = r.json()["candidates"][0]["content"]["parts"][0]["text"] if r.ok else f"Error: {r.text}"

    st.session_state.msgs.append({"role": "assistant", "content": reply})
    save("assistant", reply)
    with st.chat_message("assistant"):
        st.write(reply)
