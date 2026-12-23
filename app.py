
import os
import re
import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
from openai import OpenAI

# =====================================
# PAGE SETTINGS
# =====================================

st.set_page_config(
    page_title="Cosmic AI",
    page_icon="🌌",
    layout="wide"
)

# =====================================
# API CONNECTION
# =====================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error("Groq API key not found. Check Streamlit Secrets.")
    st.stop()

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"

# =====================================
# SESSION STATE
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "game_code" not in st.session_state:
    st.session_state.game_code = ""

if "game_prompt" not in st.session_state:
    st.session_state.game_prompt = ""

# =====================================
# AI INSTRUCTIONS
# =====================================

SYSTEM_PROMPT = """
You are Cosmic AI, a friendly and intelligent AI assistant.

If someone asks who created you, say:
"I was created by Talha
Never claim GPT-4 created you.

Be helpful, creative and friendly.
"""

# =====================================
# PURPLE THEME
# =====================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#160B35,#29104F,#40166B);
    color: white;
}

[data-testid="stSidebar"] {
    background: #100824;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stChatMessage"] {
    background: white;
    border: 2px solid #D8C5FF;
    border-radius: 18px;
    padding: 16px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] span {
    color: black !important;
}

[data-testid="stChatInput"] {
    background: #251342;
    border: 2px solid #A36BFF;
    border-radius: 18px;
}

[data-testid="stChatInput"] textarea {
    color: white !important;
    -webkit-text-fill-color: white !important;
}

.stButton > button {
    background: linear-gradient(90deg,#873FE0,#4D55DB);
    color: white;
    border: 1px solid #B58AFF;
    border-radius: 14px;
    font-weight: bold;
}

.welcome {
    text-align: center;
    padding: 35px 10px;
}

.welcome h1 {
    color: #D9B8FF;
    font-size: 50px;
    text-shadow: 0 0 25px #A45BFF;
}

.game-heading {
    text-align: center;
    color: #D9B8FF;
    font-size: 35px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown("# 🌌 COSMIC AI")
    st.caption("Your universe of possibilities")

    st.divider()

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown("### ✨ Features")
    st.write("💬 AI Chat")
    st.write("🎮 3D Game Creator")
    st.write("🌌 Creative AI")

    st.divider()
    st.caption("⚡ Powered by Groq")
    st.caption("💜 Cosmic AI 2026")

# =====================================
# WELCOME
# =====================================

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome">
        <div style="font-size:75px;">🌌</div>
        <h1>COSMIC AI</h1>
        <p>Your imagination. Your universe.</p>
        <p>✨ What would you like to create today?</p>
    </div>
    """, unsafe_allow_html=True)

# =====================================
# CHAT
# =====================================

st.markdown("## 💬 Chat with Cosmic AI")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Message Cosmic AI...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:

            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    *st.session_state.messages[-10:]
                ],
                max_completion_tokens=1000
            )

            answer = response.choices[0].message.content or "Sorry, I couldn't answer."

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.error(f"Cosmic AI error: {error}")

# =====================================
# GAME CREATOR
# =====================================

st.divider()

st.markdown("""
<div class="game-heading">🎮 COSMIC GAME CREATOR</div>
<p style="text-align:center;color:#E4D5FF;">
Describe your dream game and let Cosmic AI build it!
</p>
""", unsafe_allow_html=True)

with st.form("cosmic_game_form"):

    game_prompt = st.text_area(
        "✨ Describe your 3D game",
        placeholder="Create a 3D game with a blue ball that collects golden coins...",
        height=120
    )

    create_game = st.form_submit_button(
        "🚀 CREATE MY 3D GAME",
        use_container_width=True
    )

# =====================================
# GENERATE GAME
# =====================================

if create_game:

    if not game_prompt.strip():
        st.warning("Please describe your game first!")

    else:

        with st.spinner("🌌 Cosmic AI is building your game..."):

            try:

                game_response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": """
You are an expert 3D browser game developer.

Create a complete, working 3D game using HTML, CSS, JavaScript and Three.js r128.

Three.js CDN:
https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js

CRITICAL START BUTTON RULES:

1. Create a button with id="startButton".
2. Create a function named startGame().
3. Use:
   document.getElementById("startButton").addEventListener("click", startGame);
4. Do not use inline onclick attributes.
5. Make sure the button exists before adding the event listener.
6. The startGame function must actually start the game loop.
7. Make sure the game loop uses requestAnimationFrame.
8. Do not hide the start button until the game is ready.
9. Include a restart button with a working event listener.
10. Include keyboard controls.
11. Include a score counter.
12. Include visible instructions.
13. Include a real 3D scene, camera, lighting and objects.
14. Handle browser resizing.
15. Display a visible error if Three.js fails to load.

IMPORTANT:
- Return a complete HTML document.
- Include all CSS and JavaScript.
- Do not return placeholders.
- Do not use Python or Streamlit.
- Do not use Markdown fences.
- Make the game playable, not just an illustration.
- Return ONLY HTML.
"""
                        },
                        {
                            "role": "user",
                            "content": "Build this game: " + game_prompt
                        }
                    ],
                    max_completion_tokens=6000
                )

                generated_game = (
                    game_response.choices[0].message.content or ""
                ).strip()

                # Remove Markdown code fences

                generated_game = re.sub(
                    r"^```(?:html)?\s*",
                    "",
                    generated_game,
                    flags=re.IGNORECASE
                )

                generated_game = re.sub(
                    r"\s*```$",
                    "",
                    generated_game
                ).strip()

                # Find the HTML document if extra text exists

                match = re.search(
                    r"<!DOCTYPE html|<html",
                    generated_game,
                    flags=re.IGNORECASE
                )

                if match:
                    generated_game = generated_game[match.start():]

                # Wrap fragments in HTML

                if "<html" not in generated_game.lower():

                    generated_game = (
                        "<!DOCTYPE html><html><head>"
                        "<meta charset='UTF-8'>"
                        "<meta name='viewport' content='width=device-width, initial-scale=1.0'>"
                        "</head><body>"
                        + generated_game +
                        "</body></html>"
                    )

                # Check that code contains JavaScript

                if "<script" not in generated_game.lower():

                    st.error(
                        "Cosmic AI did not generate JavaScript. Please try again."
                    )

                else:

                    st.session_state.game_code = generated_game
                    st.session_state.game_prompt = game_prompt

                    st.success("🎉 Your game has been created!")

            except Exception as error:
                st.error(f"Game creation error: {error}")

# =====================================
# DISPLAY GAME
# =====================================

if st.session_state.game_code:

    st.divider()
    st.markdown("## 🕹️ YOUR GAME")

    st.caption("Game: " + st.session_state.game_prompt)

    components.html(
        st.session_state.game_code,
        height=750,
        scrolling=True
    )

    if st.button("🔄 CREATE ANOTHER GAME", use_container_width=True):

        st.session_state.game_code = ""
        st.session_state.game_prompt = ""
        st.rerun()

# =====================================
# FOOTER
# =====================================

st.markdown("""
<p style="text-align:center;color:#D0B5F5;padding:20px;">
🌌 COSMIC AI • Explore Your Universe ✨
</p>
""", unsafe_allow_html=True)

