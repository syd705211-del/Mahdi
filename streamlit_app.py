import streamlit as st

st.set_page_config(
    page_title="منصة مهدي للذكاء الاصطناعي",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
<div style="text-align:center">
    <div style="font-size:70px">🤖</div>
    <h1>منصة مهدي للذكاء الاصطناعي</h1>
    <p style="font-size:18px;">تطوير: عبدالرزاق مهدي</p>
</div>
<hr>
""", unsafe_allow_html=True)

st.write("### مرحبًا بك 👋")
st.write("هذه منصة تجريبية مجانية تعمل مباشرة من المتصفح.")

user_input = st.text_input("✍️ اكتب سؤالك:")

if user_input:
    st.success("تم استلام سؤالك ✅")
    st.write("🧠 **الذكاء الاصطناعي قادم قريبًا بإذن الله**")
