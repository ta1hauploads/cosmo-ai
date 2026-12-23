
import os
import re
import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
from openai import OpenAI

# =========================================
# PAGE SETTINGS
# =========================================

st.set_page_config(
    page_title="Cosmic AI",
    page_icon="🌌",
    layout="wide"
)

# =========================================
# GROQ CONNECTION
# =========================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error("Groq API key not found. Check your Streamlit Secrets.")
    st.stop()

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"

# =========================================
# SESSION STATE
# =========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "game_code" not in st.session_state:
    st.session_state.game_code = ""

if "game_prompt" not in st.session_state:
    st.session_state.game_prompt = ""

# =========================================
# COSMIC AI PERSONALITY
# =========================================

SYSTEM_PROMPT = """
You are Cosmic AI.

You are a friendly, intelligent and creative AI assistant.

You can help with:
- Questions
- Coding
- Ideas
- Learning
- Creative projects
- Game development

If asked who created you, say:
"I was created by the creator of Cosmic AI!"

Never claim GPT-4 created you.

Be friendly, natural and helpful.
"""

# =========================================
# PURPLE THEME
# =========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #160B35,
        #29104F,
        #40166B
    );
    color: white;
}

[data-testid="stSidebar"] {
    background: #100824;
    border-right: 1px solid #8653D6;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stChatMessage"] {
    background: white !important;
    border: 2px solid #D8C5FF;
    border-radius: 18px;
    padding: 16px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] strong {
    color: black !important;
}

[data-testid="stChatInput"] {
    background: #251342 !important;
    border: 2px solid #A36BFF;
    border-radius: 18px;
}

[data-testid="stChatInput"] textarea {
    color: white !important;
    -webkit-text-fill-color: white !important;
    caret-color: white !important;
}

.stButton > button {
    background: linear-gradient(
        90deg,
        #873FE0,
        #4D55DB
    ) !important;
    color: white !important;
    border: 1px solid #B58AFF;
    border-radius: 14px;
    font-weight: bold;
}

.welcome {
    text-align: center;
    padding: 40px 10px;
}

.welcome h1 {
    color: #D9B8FF;
    font-size: 52px;
    font-weight: 900;
    text-shadow: 0 0 25px #A45BFF;
}

.game-heading {
    text-align: center;
    color: #D9B8FF;
    font-size: 36px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# SIDEBAR
# =========================================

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

    st.markdown("### ✨ FEATURES")

    st.write("💬 AI Chat")
    st.write("🎮 Original 3D Game Creator")
    st.write("🌍 Create Worlds From Scratch")
    st.write("🚀 Creative AI")

    st.divider()

    st.caption("⚡ Powered by Groq")
    st.caption("💜 Cosmic AI 2026")

# =========================================
# WELCOME SCREEN
# =========================================

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome">
        <div style="font-size:80px;">🌌</div>
        <h1>COSMIC AI</h1>
        <p>Your imagination. Your universe.</p>
        <p>✨ What would you like to create today?</p>
    </div>
    """, unsafe_allow_html=True)

# =========================================
# CHAT
# =========================================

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
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },
                    *st.session_state.messages[-10:]
                ],
                max_completion_tokens=1200
            )

            answer = response.choices[0].message.content

            if not answer:
                answer = "Sorry! I couldn't generate an answer."

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.error(f"Cosmic AI error: {error}")

# =========================================
# GAME CREATOR
# =========================================

st.divider()

st.markdown("""
<div class="game-heading">
    🎮 COSMIC GAME CREATOR
</div>

<p style="text-align:center;color:#E4D5FF;">
Create completely original games from your imagination.
Cosmic AI builds them from scratch!
</p>
""", unsafe_allow_html=True)

with st.form("cosmic_game_form"):

    game_prompt = st.text_area(
        "✨ Describe your dream game",
        placeholder=(
            "Example: Create an original 3D open-world "
            "adventure game with a futuristic city, "
            "a flying character, missions and enemies."
        ),
        height=140
    )

    create_game = st.form_submit_button(
        "🚀 CREATE MY GAME FROM SCRATCH",
        use_container_width=True
    )

# =========================================
# GAME GENERATION
# =========================================

if create_game:

    if not game_prompt.strip():

        st.warning("Describe your game first!")

    else:

        with st.spinner("🌌 Cosmic AI is inventing and building your game..."):

            try:

                game_response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": """
You are COSMIC GAME ENGINE, an expert independent game developer.

YOUR JOB:
Create a complete, original, playable browser game from scratch.

You are NOT limited to templates or existing game designs.

INVENT EVERYTHING FROM THE USER'S DESCRIPTION:
- Original game mechanics
- Characters
- Enemies
- 3D environments
- Worlds
- Levels
- Missions
- Obstacles
- Rewards
- Scoring
- Controls
- Animations

TECHNOLOGY:
HTML5, CSS, JavaScript and Three.js r128.

THREE.JS CDN:
https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js

MANDATORY GAME FEATURES:

1. Return a complete HTML document.
2. Create an actual 3D scene.
3. Include camera, lighting and 3D objects.
4. Create an attractive game interface.
5. Add a START GAME button with id="startButton".
6. Attach its click event using addEventListener.
7. Create a real startGame() function.
8. The start button must start the game loop.
9. Use requestAnimationFrame for animation.
10. Add working keyboard controls.
11. Include a score system.
12. Add a restart button with a working event listener.
13. Make the game playable.
14. Handle window resizing.
15. Wait for Three.js to load before initializing the game.
16. Display an error if Three.js cannot load.
17. Do not hide the start button before the game is ready.
18. Do not use inline onclick attributes.
19. Do not return a picture or description instead of a game.
20. Do not return placeholder code.

IMPORTANT:
The user expects an original game, not a reused fixed game template.

Build the complete game using your own generated HTML, CSS and JavaScript.

Return ONLY the HTML document.
Do not use Markdown code fences.
"""
                        },
                        {
                            "role": "user",
                            "content": (
                                "Invent and build this original game completely "
                                "from scratch: " + game_prompt
                            )
                        }
                    ],
                    max_completion_tokens=6000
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

                # Extract HTML if extra text exists

                match = re.search(
                    r"<!DOCTYPE html|<html",
                    generated_game,
                    flags=re.IGNORECASE
                )

                if match:
                    generated_game = generated_game[match.start():]

                # Wrap HTML fragments

                if "<html" not in generated_game.lower():

                    generated_game = (
                        "<!DOCTYPE html>"
                        "<html>"
                        "<head>"
                        "<meta charset='UTF-8'>"
                        "<meta name='viewport' "
                        "content='width=device-width, initial-scale=1.0'>"
                        "<title>Cosmic Original Game</title>"
                        "</head>"
                        "<body>"
                        + generated_game +
                        "</body>"
                        "</html>"
                    )

                # Validate JavaScript

                if "<script" not in generated_game.lower():

                    st.error(
                        "Cosmic AI did not generate playable JavaScript. "
                        "Please try another description."
                    )

                else:

                    st.session_state.game_code = generated_game
                    st.session_state.game_prompt = game_prompt

                    st.success(
                        "🎉 Your original game has been created!"
                    )

            except Exception as error:

                st.error(f"Game creation error: {error}")

# =========================================
# DISPLAY GAME
# =========================================

if st.session_state.game_code:

    st.divider()

    st.markdown("## 🕹️ YOUR ORIGINAL GAME")

    st.caption(
        "Created from scratch: "
        + st.session_state.game_prompt
    )

    components.html(
        st.session_state.game_code,
        height=750,
        scrolling=True
    )

    if st.button(
        "🔄 CREATE ANOTHER ORIGINAL GAME",
        use_container_width=True
    ):

        st.session_state.game_code = ""
        st.session_state.game_prompt = ""
        st.rerun()

# =========================================
# FOOTER
# =========================================

st.markdown("""
<p style="text-align:center;color:#D0B5F5;padding:20px;">
🌌 COSMIC AI • Explore Your Universe ✨
</p>
""", unsafe_allow_html=True)
