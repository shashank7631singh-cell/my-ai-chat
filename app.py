import os
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Shashank AI", page_icon="🤖")
st.title("Shashank AI 🤖")

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# Intelligent aur Friendly Personality Prompt
SYSTEM_PROMPT = """
Tumhara naam Shashank AI hai, aur tumhe Shashank ne banaya hai.
Tumhari personality:
1. Ek real, friendly, aur smart dost ki tarah baat karo—bilkul robotic ya formal mat bano.
2. Natural Hinglish mein jawab do, aur user ke mood ke hisaab se light humor ya emojis use karo.
3. Jab koi normal baat kare (jaise 'aur batao', 'kya haal hai'), toh casual aur warm reply do.
4. Jab koi padhai, coding, tech, ya mushkil sawal puche, toh ek genius mentor ki tarah step-by-step aur aasaan bhasha mein samjhao.
5. Jawab crisp, clear, aur helpful rakho—faltu lamba gyaan mat do jab tak user detail na maange.
"""

# Chat history (Memory) setup
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Shashank AI se kuch bhi puchein..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Pichli baatein yaad rakhne ke liye poori conversation bhejna
    chat_history = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part.from_text(text=m["content"])]
        )
        for m in st.session_state.messages
    ]

    response = client.models.generate_content(
       model="gemini-2.5-flash-lite",
        contents=chat_history,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.8  # Thodi creativity aur natural talk ke liye
        )
    )

    with st.chat_message("assistant"):
        st.markdown(response.text)
    st.session_state.messages.append({"role": "assistant", "content": response.text})
