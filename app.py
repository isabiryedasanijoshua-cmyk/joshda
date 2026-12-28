
import streamlit as st
st.set_page_config(page_title="JOSHDA", page_icon="🌍")
st.title("🌍 JOSHDA")
st.subheader("Worldwide Intelligence")
st.write("Created by **Joshua Dasani** | Founder, Zenex Industries Limited | Uganda")
st.success("Think 100 Times, Warn 20 Mins Ahead")
menu = st.selectbox("Choose Intelligence", ["Security","Climate Satellite","Human Nature","Intelligence"])
q = st.text_input("Ask JOSHDA")
if st.button("Ask"):
    s = q.lower()
    if "long" in s or "live" in s or "life" in s:
        a = "To live longer: clean water, balanced food, sleep 7-8hrs, walk daily, no smoking, less alcohol/sugar, peace of mind, family love, medical checkups."
    elif "rain" in s or "climate" in s or "weather" in s or "flood" in s:
        a = "Climate Satellite: Watch clouds, river levels, and warnings. Think 100 times, warn 20 mins ahead. Move to high ground if flood risk."
    elif "security" in s or "danger" in s or "safe" in s or "thief" in s:
        a = "Security: Stay alert, lock doors, know your neighbours, avoid dark isolated places, report danger early. Warn 20 mins ahead."
    elif "who" in s or "joshda" in s or "joshua" in s:
        a = "JOSHDA is Worldwide Intelligence created by Joshua Dasani, Founder of Zenex Industries Limited, Uganda."
    elif "sick" in s or "health" in s or "body" in s:
        a = "Human Nature: Rest, drink water, eat fruits/vegetables, and see a doctor if sickness continues. Do not self-medicate blindly."
    else:
        a = f"JOSHDA [{menu}] thinking 100 times about: {q}. Ask about life, health, security, rain, climate, or who is JOSHDA for a direct answer."
    st.write(f"**JOSHDA [{menu}]:** {a}")
