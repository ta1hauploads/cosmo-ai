
import os
import re
import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
from openai import OpenAI

# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="Cosmic AI",
    page_icon="🌌",
    layout="wide"
)

# ==========================================
# GROQ CONNECTION
# ==========================================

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

# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "game_code" not in st.session_state:
    st.session_state.game_code = ""

if "game_prompt" not in st.session_state:
    st.session_state.game_prompt = ""

# ==========================================
# AI IDENTITY
# ==========================================

SYSTEM_PROMPT = """
You are Cosmic AI, a friendly, intelligent and creative AI assistant.

You are the AI assistant of the Cosmic AI project.

If someone asks who created, made or owns you, say:
"I was created by the creator of Cosmic AI!"

Never claim that GPT-4 or a GPT-4 tech team created you.
Never invent the creator's name.

You use Groq to access your AI model when asked about your technology.

Be friendly, helpful, natural and conversational.
Explain things clearly.
"""

# ==========================================
# PURPLE DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #160B35,
        #29104F,
        #40166B
    ) !important;
    color: white !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: transparent !important;
}

[data-testid="stSidebar"] {
    background: #100824 !important;
    border-right: 1px solid #8653D6 !important;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stChatMessage"] {
    background: white !important;
    border: 2px solid #D8C5FF !important;
    border-radius: 18px !important;
    padding: 18px !important;
    margin-bottom: 15px !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] code {
    color: black !important;
    -webkit-text-fill-color: black !important;
}

[data-testid="stChatInput"] {
    background: #251342 !important;
    border: 2px solid #A36BFF !important;
    border-radius: 18px !important;
}

[data-testid="stChatInput"] textarea {
    color: white !important;
    -webkit-text-fill-color: white !important;
    caret-color: white !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #D6C3F5 !important;
    -webkit-text-fill-color: #D6C3F5 !important;
}

.stButton > button {
    background: linear-gradient(
        90deg,
        #873FE0,
        #4D55DB
    ) !important;
    color: white !important;
    border: 1px solid #B58AFF !important;
    border-radius: 14px !important;
    font-weight: bold !important;
}

.welcome {
    text-align: center;
    padding: 45px 10px 25px;
}

.welcome h1 {
    color: #D9B8FF !important;
    font-size: 52px;
    font-weight: 900;
    text-shadow: 0 0 25px #A45BFF;
}

.welcome p {
    color: #E4D5FF !important;
    font-size: 18px;
}

.game-heading {
    text-align: center;
    color: #D9B8FF;
    font-size: 35px;
    font-weight: bold;
}

.footer {
    text-align: center;
    color: #D0B5F5;
    margin-top: 40px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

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

# ==========================================
# WELCOME SCREEN
# ==========================================

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome">
        <div style="font-size:80px;">🌌</div>
        <h1>COSMIC AI</h1>
        <p>Your imagination. Your universe.</p>
        <p>✨ What would you like to create today?</p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# CHAT HISTORY
# ==========================================

st.markdown("## 💬 Chat with Cosmic AI")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================================
# CHAT INPUT
# ==========================================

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
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },
                    *st.session_state.messages[-10:]
                ],
                max_completion_tokens=1000
            )

            answer = response.choices[0].message.content

            if not answer:
                answer = "Sorry! I couldn't generate a response."

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.error(f"Cosmic AI error: {error}")

# ==========================================
# COSMIC 3D GAME CREATOR
# ==========================================

st.divider()

st.markdown("""
<div class="game-heading">
    🎮 COSMIC GAME CREATOR
</div>
<p style="text-align:center;color:#E4D5FF;">
    Describe your dream game and let Cosmic AI build it!
</p>
""", unsafe_allow_html=True)

with st.form("cosmic_game_form"):

    game_prompt = st.text_area(
        "✨ Describe your 3D game",
        placeholder=(
            "Example: Create a 3D racing game "
            "with a red sports car, a city, "
            "obstacles and a score counter."
        ),
        height=120
    )

    create_game = st.form_submit_button(
        "🚀 CREATE MY 3D GAME",
        use_container_width=True
    )

# ==========================================
# GENERATE GAME
# ==========================================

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
You are Cosmic AI, an expert browser game developer.

Create a COMPLETE and PLAYABLE 3D browser game.

TECHNOLOGY:
- HTML5
- CSS
- JavaScript
- Three.js version r128 from:
https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js

IMPORTANT RULES:

1. Return one complete HTML document.
2. Include all CSS and JavaScript.
3. Load Three.js using a normal script tag.
4. Wait for Three.js to load before initializing the game.
5. Create the 3D scene, camera and renderer.
6. Create actual 3D objects.
7. Include a visible START GAME button.
8. Make the Start button actually work.
9. Include keyboard controls.
10. Include a score counter.
11. Include a working restart button.
12. Show instructions on screen.
13. Handle window resizing.
14. Display an error if Three.js fails to load.
15. Do not use Python or Streamlit in the game.
16. Do not return placeholder code.
17. Do not return Markdown code fences.

The game must actually be playable.

Return ONLY the complete HTML document.
"""
                        },
                        {
                            "role": "user",
                            "content": (
                                "Create this 3D game: "
                                + game_prompt
                            )
                        }
                    ],
                    max_completion_tokens=4000
                )

                generated_game = (
                    game_response.choices[0].message.content or ""
                ).strip()

                # Remove Markdown fences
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

                # Accept HTML fragments too
                if "<html" not in generated_game.lower():

                    generated_game = (
                        "<!DOCTYPE html>"
                        "<html>"
                        "<head>"
                        "<meta charset='UTF-8'>"
                        "<meta name='viewport' "
                        "content='width=device-width, initial-scale=1.0'>"
                        "<title>Cosmic Game</title>"
                        "</head>"
                        "<body>"
                        + generated_game +
                        "</body>"
                        "</html>"
                    )

                if (
                    "<script" not in generated_game.lower()
                    or "javascript" not in generated_game.lower()
                    and "three" not in generated_game.lower()
                ):

                    st.error(
                        "The AI did not generate playable JavaScript. "
                        "Try a simpler game description."
                    )

                else:

                    st.session_state.game_code = generated_game
                    st.session_state.game_prompt = game_prompt

                    st.success("🎉 Your game has been created!")

            except Exception as error:

                st.error(f"Game creation error: {error}")

# ==========================================
# DISPLAY GAME
# ==========================================

if st.session_state.game_code:

    st.divider()

    st.markdown("## 🕹️ YOUR GAME")

    st.caption(
        "Game description: "
        + st.session_state.game_prompt
    )

    components.html(
        st.session_state.game_code,
        height=700,
        scrolling=True
    )

    if st.button(
        "🔄 CREATE ANOTHER GAME",
        use_container_width=True
    ):

        st.session_state.game_code = ""
        st.session_state.game_prompt = ""
        st.rerun()

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    🌌 COSMIC AI • Explore Your Universe ✨
</div>
""", unsafe_allow_html=True)





