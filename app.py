import streamlit as st
import requests

st.set_page_config(
    page_title="ResumeForge AI",
    layout="wide",
    page_icon="📄"
)

# ---------- STYLE (GREEN THEME) ----------
st.markdown("""
<style>
.main-header {
    background: linear-gradient(135deg, #11998e, #38ef7d);
    padding: 2rem;
    border-radius: 12px;
    color: white;
    text-align: center;
    margin-bottom: 2rem;
}
.card {
    background: #f9f9f9;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 4px 8px rgba(0,0,0,0.08);
    margin-bottom: 1rem;
}
.stButton>button {
    background: linear-gradient(135deg, #11998e, #38ef7d);
    color: white;
    border-radius: 8px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

BASE_URL = "http://127.0.0.1:8000"

st.markdown('<div class="main-header"><h1>ResumeForge AI</h1><p>AI Resume Analyzer</p></div>', unsafe_allow_html=True)

page = st.sidebar.selectbox(
    "Navigation",
    ["Upload Resume", "Ask Resume Questions", "ATS Score Checker", "Interview Question Generator"]
)

# ---------------- UPLOAD ----------------

def upload_resume_page():
    st.header("Upload Resume")

    file = st.file_uploader("Upload PDF or DOCX", type=["pdf","docx"])

    if st.button("Upload"):
        if file:
            res = requests.post(
                f"{BASE_URL}/upload",
                files={"file": (file.name, file, file.type)}
            )
            if res.status_code == 200:
                st.success("Resume indexed successfully ✅")
            else:
                st.error(res.text)


# ---------------- ASK CHAT ----------------

def ask_questions_page():
    st.header("Ask Resume Questions")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    if prompt := st.chat_input("Ask about resume..."):

        st.session_state.messages.append({"role":"user","content":prompt})

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                r = requests.post(f"{BASE_URL}/ask", json={"question":prompt})
                ans = r.json().get("answer","No answer")

                st.markdown(ans)

        st.session_state.messages.append({"role":"assistant","content":ans})


# ---------------- ATS SCORE ----------------

def ats_score_page():
    st.header("ATS Score Checker")

    role = st.text_input("Job role")

    if st.button("Analyze"):
        if role:
            with st.spinner("Analyzing..."):
                r = requests.post(
                    f"{BASE_URL}/ats-score",
                    json={"job_role":role}
                )

                data = r.json()

                st.subheader("ATS Analysis")

                # ✅ FIX — clean text output
                text = data.get("analysis","")
                st.markdown(text)


# ---------------- INTERVIEW QA ----------------

def interview_qa_page():
    st.header("Interview Question Generator")

    role = st.text_input("Job role for interview")

    if st.button("Generate"):
        if role:
            with st.spinner("Generating..."):
                r = requests.post(
                    f"{BASE_URL}/interview-qa",
                    json={"job_role":role}
                )

                data = r.json()

                st.subheader("Interview Q&A")

                # ✅ FIX — clean chatbot style output
                qa_text = data.get("qa","")
                st.markdown(qa_text)


# ---------------- ROUTER ----------------

if page == "Upload Resume":
    upload_resume_page()

elif page == "Ask Resume Questions":
    ask_questions_page()

elif page == "ATS Score Checker":
    ats_score_page()

elif page == "Interview Question Generator":
    interview_qa_page()
