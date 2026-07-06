import streamlit as st
from agents import run_agent

st.set_page_config(page_title="AI Multi-Tool Assistant",
    page_icon="🤖",
    layout="wide")

st.title("🤖 AI Multi-Tool Assistant")

st.markdown(
    """
    Ask about weather, discover GitHub repositories,
    or ask general questions.
    """
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Tools Available","2")

with col2:
    st.metric("Weather API", "Online")

with col3:
    st.metric("GitHub API", "Online")


with st.sidebar:
    st.header("🛠 Available Tools")

    st.write("🌤 Weather Tool")
    st.write("💻 GitHub Repository Search")
    st.write("🧠 General AI Knowledge")

    st.divider()

    if "messages" not in st.session_state:
        st.session_state.messages=[]

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


query = st.chat_input("Ask anything...")

if query:
    st.session_state.messages.append(
        {"role":"user",
         "content": query}
    )

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = run_agent(query)
            st.markdown(answer)

    
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }

)