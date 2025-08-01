import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Career Guidance Bot",
    page_icon="🎯",
    layout="centered"
)

# Header section
st.markdown("""
    <style>
    .title {
        font-size:40px;
        font-weight:800;
        text-align:center;
        color: #4CAF50;
        font-family: 'Segoe UI';
    }
    .subtitle {
        font-size:20px;
        text-align:center;
        color: #333;
        margin-bottom: 30px;
    }
    </style>
    <div class="title">🎯 Career Guidance Bot</div>
    <div class="subtitle">Get personalized career suggestions based on your interests</div>
""", unsafe_allow_html=True)

# Form input
with st.form("career_form"):
    st.write("### 🤔 Answer a few questions")

    col1, col2 = st.columns(2)
    with col1:
        creative = st.checkbox("Are you creative?")
        visuals = st.checkbox("Do you like visuals?")
        speaking = st.checkbox("Do you enjoy public speaking?")
    with col2:
        logic = st.checkbox("Do you like logical thinking?")
        math = st.checkbox("Are you good at math?")
        law = st.checkbox("Are you interested in law?")

    submitted = st.form_submit_button("🔍 Get Suggestion")

# Output logic
if submitted:
    if creative and visuals:
        st.success("🎨 You might love a career in **Design**!")
    elif logic and math:
        st.success("💻 Programming or Engineering could be a great fit!")
    elif speaking and law:
        st.success("⚖️ Consider Civil Services or a career in Law.")
    else:
        st.warning("Please select more options to get a better suggestion.")
