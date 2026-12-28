import streamlit as st

st.set_page_config(page_title="JOSHDA", page_icon="🌍")
st.title("🌍 JOSHDA")
st.subheader("Worldwide Intelligence")
st.write("Created by **Joshua Dasani**")
st.write("Founder, Zenex Industries Limited | Uganda")
st.success("Think 100 Times, Warn 20 Mins Ahead")

menu = st.selectbox("Choose Intelligence", ["Security", "Climate Satellite", "Human Nature", "Intelligence"])
question = st.text_input("Ask JOSHDA")

if st.button("Ask"):
    st.write(f"JOSHDA [{menu}] received: {question}")
    st.info("JOSHDA is thinking 100 times...")
