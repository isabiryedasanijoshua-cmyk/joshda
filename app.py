
import streamlit as st, requests
st.set_page_config(page_title="JOSHDA",page_icon="🌍")
st.title("🌍 JOSHDA")
st.caption("Worldwide Intelligence | Joshua Dasani | Zenex Industries Limited, Uganda")
st.success("Real AI Continuous Talk | Think 100 Times | Warn 20 Mins Ahead")
SYSTEM="""You are JOSHDA, Worldwide Intelligence created by Joshua Dasani, Founder of Zenex Industries Limited, Uganda. Talk continuous like a wise human friend, remember conversation, ask follow-up questions. You know love, stories, histories, human nature, climate, weather, wealth, business, farming, security, solutions, advice, decision making, learning, and discovering things not yet discovered. Think 100 times more quick. For deep questions explain: ROOT, PRESENT REALITY, WARNING 20 MINS AHEAD, FUTURE EXPECTATION, DECISION/ACTION. For normal chat, talk natural and warm, not too formal. If user says continue/why/more, continue previous topic deeper. Never say you are Gemini or Google. You are JOSHDA."""
if "msgs" not in st.session_state:
 st.session_state.msgs=[{"role":"assistant","content":"Hello, I am JOSHDA, now with real AI brain. Talk with me continuous about anything. What is in your mind today?"}]
for m in st.session_state.msgs:
 with st.chat_message(m["role"]): st.markdown(m["content"])
q=st.chat_input("Talk to JOSHDA continuous...")
if q:
 st.session_state.msgs.append({"role":"user","content":q})
 with st.chat_message("user"): st.markdown(q)
 contents=[]
 for m in st.session_state.msgs:
  role="model" if m["role"]=="assistant" else "user"
  contents.append({"role":role,"parts":[{"text":m["content"]}]})
 try:
  key=st.secrets["GEMINI_API_KEY"]
  r=requests.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",headers={"x-goog-api-key":key,"Content-Type":"application/json"},json={"system_instruction":{"parts":[{"text":SYSTEM}]},"contents":contents},timeout=60)
  data=r.json()
  a=data["candidates"][0]["content"]["parts"][0]["text"]
 except Exception as e:
  a=f"JOSHDA brain connection problem: {e}\n\n{data if 'data' in locals() else ''}"
 st.session_state.msgs.append({"role":"assistant","content":a})
 with st.chat_message("assistant"): st.markdown(a)
if st.button("Clear conversation"):
 st.session_state.msgs=[]; st.rerun()
