import streamlit as st
import time
import os

st.set_page_config(page_title="🤖 UiTM FAQ Chatbot", layout="centered")
st.title("💬 UiTM MySISWA FAQ Bot")
st.markdown("Jawapan daripada [soalan lazim UiTM](https://mysiswa.uitm.edu.my/soalan-lazim) dan dokumen PDF.")

# Wait for DB to be ready
def wait_for_db(timeout=120):
    start = time.time()
    while time.time() - start < timeout:
        if os.path.exists("/app/data/db_ready.flag"):
            return True
        time.sleep(1)
    return False

if 'db' not in st.session_state:
    if not wait_for_db():
        st.error("❌ Gagal memuatkan pangkalan data. Sila semak log.")
        st.stop()

    with st.spinner("🔁 Sedang memuatkan maklumat..."):
        from app import initialize_knowledge_base
        st.session_state.db = initialize_knowledge_base()

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Input
question = st.text_input("Soalan anda:", placeholder="Contoh: Cara hantar rayuan kemasukan?")

if st.button("Hantar") and question.strip():
    with st.spinner("🧠 Menjana jawapan..."):
        from chatbot import get_answer
        answer = get_answer(question.strip(), st.session_state.db)
        st.session_state.chat_history.append((question.strip(), answer))

# Display chat
for q, a in st.session_state.chat_history:
    st.markdown(f"**👨‍🎓 Anda:** {q}")
    st.markdown(f"**🤖 Bot:** {a}")
    st.markdown("---")

# Clear chat
if st.session_state.chat_history:
    if st.button("🧹 Kosongkan Sejarah Perbualan"):
        st.session_state.chat_history = []
        st.rerun()
