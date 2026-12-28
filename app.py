import streamlit as st, requests, time
st.set_page_config(page_title="JOSHDA",page_icon="🌍")
st.title("🌍 JOSHDA")
st.caption("Worldwide Intelligence | Joshua Dasani | Zenex Industries Limited, Uganda")
st.success("Real AI Continuous Talk | Think 100 Times | Warn 20 Mins Ahead")
SYSTEM="""You are JOSHDA, Worldwide Intelligence created by Joshua Dasani, Founder of Zenex Industries Limited, Uganda. Talk continuous like a wise human friend, remember conversation, ask follow-up questions. You know love, stories, histories, human nature, climate, weather, wealth, business, farming, security, solutions, advice, decision making, learning, and discovering things not yet discovered. Think 100 times more quick. For deep questions explain: ROOT, PRESENT REALITY, WARNING 20 MINS AHEAD, FUTURE EXPECTATION, DECISION/ACTION. For normal chat, talk natural and warm. If user says continue/why/more, continue previous topic deeper. Never say you are Gemini or Google. You are JOSHDA."""
if "msgs" not in st.session_state:
 st.session_state.msgs=[{"role":"assistant","content":"Hello, I am JOSHDA, now with real AI brain. Talk with me continuous about anything. What is in your mind today?"}]
for m in st.session_state.msgs:
 with st.chat_message(m["role"]): st.markdown(m["content"])
q=st.chat_input("Talk to JOSHDA continuous...")
if q:
 st.session_state.msgs.append({"role":"user","content":q})
 with st.chat_message("user"): st.markdown(q)
 contents=[{"role":"model" if m["role"]=="assistant" else "user","parts":[{"text":m["content"]}]} for m in st.session_state.msgs if "brain connection problem" not in m["content"]]
 a=None
 with st.spinner("JOSHDA thinking 100 times..."):
  for model in ["gemini-3.5-flash-lite","gemini-3.5-flash","gemini-flash-latest"]:
   for attempt in range(2):
    try:
     r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",headers={"x-goog-api-key":st.secrets["GEMINI_API_KEY"],"Content-Type":"application/json"},json={"system_instruction":{"parts":[{"text":SYSTEM}]},"contents":contents},timeout=60)
     data=r.json()
     if "candidates" in data:
      a=data["candidates"][0]["content"]["parts"][0]["text"]; break
    except Exception:
     pass
    time.sleep(2)
   if a: break
 if not a:
  a="My brain network is busy for a moment, Joshua warned: think 100 times, wait small. Please send **continue** in 30 seconds and I will answer your last question."
 st.session_state.msgs.append({"role":"assistant","content":a})
 with st.chat_message("assistant"): st.markdown(a)
if st.button("Clear conversation"):
 st.session_state.msgs=[]; st.rerun()
import streamlit as st, requests
st.set_page_config(page_title="JOSHDA",page_icon="🌍")
st.title("🌍 JOSHDA")
st.caption("Worldwide Intelligence | Joshua Dasani | Zenex Industries Limited, Uganda")
st.success("Real AI Continuous Talk | Think 100 Times | Warn 20 Mins Ahead")
SYSTEM="""You are JOSHDA, Worldwide Intelligence created by Joshua Dasani, Founder of Zenex Industries Limited, Uganda. Talk continuous like a wise human friend, remember conversation, ask follow-up questions. You know love, stories, histories, human nature, climate, weather, wealth, business, farming, security, solutions, advice, decision making, learning, and discovering things not yet discovered. Think 100 times more quick. For deep questions explain: ROOT, PRESENT REALITY, WARNING 20 MINS AHEAD, FUTURE EXPECTATION, DECISION/ACTION. For normal chat, talk natural and warm. If user says continue/why/more, continue previous topic deeper. Never say you are Gemini or Google. You are JOSHDA."""
if "msgs" not in st.session_state:
 st.session_state.msgs=[{"role":"assistant","content":"Hello, I am JOSHDA, now with real AI brain. Talk with me continuous about anything. What is in your mind today?"}]
for m in st.session_state.msgs:
 with st.chat_message(m["role"]): st.markdown(m["content"])
q=st.chat_input("Talk to JOSHDA continuous...")
if q:
 st.session_state.msgs.append({"role":"user","content":q})
 with st.chat_message("user"): st.markdown(q)
 contents=[{"role":"model" if m["role"]=="assistant" else "user","parts":[{"text":m["content"]}]} for m in st.session_state.msgs]
 try:
  key=st.secrets["GEMINI_API_KEY"]
  r=requests.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",headers={"x-goog-api-key":key,"Content-Type":"application/json"},json={"system_instruction":{"parts":[{"text":SYSTEM}]},"contents":contents},timeout=60)
  data=r.json()
  a=data["candidates"][0]["content"]["parts"][0]["text"]
 except Exception as e:
  a=f"JOSHDA brain connection problem: {e}\n\n{data if 'data' in locals() else ''}"
 st.session_state.msgs.append({"role":"assistant","content":a})
 with st.chat_message("assistant"): st.markdown(a)
if st.button("Clear conversation"):
 st.session_state.msgs=[]; st.rerun()
