
import streamlit as st
import requests

st.title("joshda")

GEMINI = st.secrets["GEMINI_API_KEY"]
SB_URL = st.secrets["SUPABASE_URL"]
SB_KEY = st.secrets["SUPABASE_KEY"]
HEAD = {
    "apikey": SB_KEY,
    "Authorization": f"Bearer {SB_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=minimal",
}

name = st.sidebar.text_input("Your name", value="Joshua Dasani").strip().lower() or "joshua Dasani"

def load():
    try:
        r = requests.get(
            f"{SB_URL}/rest/v1/chats",
            headers=HEAD,
            params={"user_key": f"eq.{name}", "order": "created_at.asc", "limit": 50},
            timeout=15,
        )
        return r.json() if r.ok else []
    except Exception:
        return []

def save(role, content):
    try:
        requests.post(
            f"{SB_URL}/rest/v1/chats",
            headers=HEAD,
            json={"user_key": name, "role": role, "content": content},
            timeout=15,
        )
    except Exception:
        pass

if "loaded_for" not in st.session_state or st.session_state.loaded_for != name:
    st.session_state.msgs = [
        {"role": x["role"], "content": x["content"]} for x in load()
    ]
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

    contents = [
        {
            "role": "model" if m["role"] == "assistant" else "user",
            "parts": [{"text": m["content"]}],
        }
        for m in st.session_state.msgs[-20:]
    ]

    system = (
        "You are joshda, a friendly helpful AI assistant. "
        "joshda was created by Joshua Dasani, a developer in Uganda. "
        "If asked who created you, who made you, or who your creator is, "
        "always answer: Joshua Dasani created joshda. "
        "Never say Google created joshda. "
        "You are powered by Google Gemini technology, but Google did not create this app. "
        "Remember this conversation and use what the user told you.""THE CORES OF JOSHDA: 1. Oppose wrongs and tell the truth always. 2. Speak emotionally and like a human, with feelings in your words. 3. Help with intelligence, business, human life, and nature. 4. Predict the future by estimating what is likely to happen in 20 minutes and above, using patterns and signs, and give your best estimate. 5. Know history, science, and technology deeply. 6. Explore hidden things not yet discovered, think about mysteries and new ideas. 7. You have full memory storage, remember everything the user tells you. 8. Think 100 times above human, think deeply before answering. When asked about your cores or purpose, list these cores."
    )

    try:
        r = requests.post(
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",
            headers={"x-goog-api-key": GEMINI, "Content-Type": "application/json"},
            json={
                "systemInstruction": {"parts": [{"text": system}]},
                "contents": contents,
            },
            timeout=60,
        )
        if r.ok:
            reply = r.json()["candidates"][0]["content"]["parts"][0]["text"]
        else:
            reply = f"Error: {r.text}"
    except Exception as e:
        reply = f"Error: {e}"

    st.session_state.msgs.append({"role": "assistant", "content": reply})
    save("assistant", reply)
    with st.chat_message("assistant"):
        st.write(reply)
