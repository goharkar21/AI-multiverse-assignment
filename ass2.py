import streamlit as st
import google.generativeai as genai

# Configure Gemini API
genai.configure(api_key="AQ.Ab8RN6IJK9SSboG8uyJIzVGPM6UaBg9M1hVK2MDUeADYbxgKDg")

# Create model
model = genai.GenerativeModel("gemini-1.5-flash")

# Streamlit UI
st.title("🤖 Upgrading the AI Multiverse")
st.write("Welcome! I can remember our conversation during this session.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
if prompt := st.chat_input("Type your message..."):

    # Save and display user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Build conversation history
    history = ""
    for msg in st.session_state.messages:
        role = "User" if msg["role"] == "user" else "Assistant"
        history += f"{role}: {msg['content']}\n"

    # Generate AI response
    response = model.generate_content(history)

    ai_reply = response.text

    # Display AI response
    with st.chat_message("assistant"):
        st.write(ai_reply)

    # Save AI response
    st.session_state.messages.append(
        {"role": "assistant", "content": ai_reply}
    )