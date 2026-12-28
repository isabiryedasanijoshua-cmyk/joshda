
import streamlit as st
st.set_page_config(page_title="JOSHDA", page_icon="🌍")
st.title("🌍 JOSHDA")
st.subheader("Worldwide Intelligence")
st.write("Created by **Joshua Dasani** | Founder, Zenex Industries Limited | Uganda")
st.success("Think 100 Times, Warn 20 Mins Ahead")
menu = st.selectbox("Choose Intelligence", ["Security","Climate Satellite","Human Nature","Intelligence","Farming","Money & Business","Family"])
q = st.text_input("Ask JOSHDA")
if st.button("Ask"):
    s=q.lower()
    if "long" in s or "live" in s or "life" in s: a="To live longer: clean water, balanced food, sleep 7-8hrs, walk daily, no smoking, less alcohol/sugar, peace of mind, family love, medical checkups."
    elif "rain" in s or "climate" in s or "weather" in s or "flood" in s: a="Climate Satellite: Watch clouds, river levels, warnings. Think 100 times, warn 20 mins ahead. Move to high ground if flood risk."
    elif "security" in s or "danger" in s or "safe" in s or "thief" in s: a="Security: Stay alert, lock doors, know neighbours, avoid dark isolated places, report danger early."
    elif "who" in s or "joshda" in s or "joshua" in s: a="JOSHDA is Worldwide Intelligence created by Joshua Dasani, Founder of Zenex Industries Limited, Uganda."
    elif "farm" in s or "crop" in s or "maize" in s or "banana" in s or "soil" in s: a="Farming: Test soil, plant at start of rains, use manure/compost, space crops well, weed early, store harvest dry."
    elif "money" in s or "business" in s or "rich" in s or "job" in s or "sell" in s: a="Money: Start small, solve a real problem, keep records, save first, reinvest profit, do not borrow for luxury."
    elif "love" in s or "wife" in s or "husband" in s or "marriage" in s or "family" in s: a="Family: Respect, listen, speak truth with kindness, provide, forgive, pray/plan together. Love is action daily."
    elif "child" in s or "children" in s or "baby" in s or "school" in s: a="Children: Feed well, immunize, teach reading, discipline with love, protect from danger, encourage questions."
    elif "sick" in s or "health" in s or "pain" in s or "fever" in s: a="Health: Rest, drink clean water, eat fruits/vegetables, see a doctor/health centre if fever/pain continues."
    elif "dream" in s or "future" in s or "success" in s: a="Success: Think 100 times, learn one skill deeply, work daily small steps, avoid bad company, never give up."
    else: a=f"JOSHDA [{menu}] thinking 100 times about: {q}. Ask about life, farming, money, family, children, security, rain, health, success."
    st.write(f"**JOSHDA [{menu}]:** {a}")
