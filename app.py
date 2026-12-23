
import os
import json
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from streamlit_mic_recorder import speech_to_text
import streamlit.components.v1 as components

# =====================================
# PAGE SETTINGS
# =====================================

st.set_page_config(
    page_title="COSMIC AI",
    page_icon="🤖",
    layout="wide"
)

# =====================================
# GROQ CONNECTION
# =====================================

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not found. Check your .env file.")
    st.stop()

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# =====================================
# SESSION MEMORY
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

# =====================================
# STOP VOICE
# =====================================

def stop_voice():
    components.html("""
    <script>
    if (window.speechSynthesis) {
        window.speechSynthesis.cancel();
    }
    </script>
    """, height=0)


# =====================================
# FRIENDLY FEMALE VOICE
# =====================================

def speak_answer(answer):

    safe_text = json.dumps(answer).replace("</", "<\\/")

    html = f"""
    <!DOCTYPE html>
    <html>
    <body style="margin:0;background:transparent;font-family:Arial;">

    <button id="speak" style="
        background:linear-gradient(90deg,#873FE0,#4D55DB);
        color:white;
        border:1px solid #B58AFF;
        border-radius:12px;
        padding:10px 18px;
        font-size:14px;
        font-weight:bold;
        cursor:pointer;
    ">🔊 Play Again</button>

    <p id="status" style="color:#D9B8FF;font-size:12px;"></p>

    <script>
    const answer = {safe_text};
    const synth = window.speechSynthesis;

    let femaleVoice = null;

    function findFemaleVoice() {{

        const voices = synth.getVoices();

        const femaleNames = [
            "aria", "jenny", "zira", "samantha",
            "ava", "susan", "hazel", "sonia",
            "michelle", "karen", "victoria",
            "eva", "natasha", "google uk english female",
            "female"
        ];

        femaleVoice = voices.find(voice =>
            voice.lang.toLowerCase().startsWith("en") &&
            femaleNames.some(name =>
                voice.name.toLowerCase().includes(name)
            )
        );

        return femaleVoice;
    }}

    function speak() {{

        synth.cancel();

        const voice = findFemaleVoice();
        const status = document.getElementById("status");

        if (!voice) {{
            status.textContent =
                "No recognized female-sounding English voice found.";
            return;
        }}

        const message = new SpeechSynthesisUtterance(answer);

        message.voice = voice;
        message.lang = voice.lang;
        message.rate = 0.92;
        message.pitch = 1.08;
        message.volume = 1;

        status.textContent = "Voice: " + voice.name;

        message.onstart = function() {{
            document.getElementById("speak").textContent =
                "💜 Speaking...";
        }};

        message.onend = function() {{
            document.getElementById("speak").textContent =
                "🔊 Play Again";
        }};

        message.onerror = function() {{
            document.getElementById("speak").textContent =
                "🔊 Play Again";
        }};

        synth.speak(message);
    }}

    document.getElementById("speak").onclick = speak;

    synth.onvoiceschanged = function() {{
        findFemaleVoice();
    }};

    setTimeout(speak, 1200);

    window.addEventListener("pagehide", function() {{
        synth.cancel();
    }});

    document.addEventListener("visibilitychange", function() {{
        if (document.hidden) {{
            synth.cancel();
        }}
    }});

    </script>
    </body>
    </html>
    """

    components.html(html, height=75, scrolling=False)


# =====================================
# PURPLE DESIGN
# =====================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg, #160B35, #29104F, #40166B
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
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] em,
[data-testid="stChatMessage"] code {
    color: black !important;
    -webkit-text-fill-color: black !important;
}

[data-testid="stChatInput"] {
    background: #251342 !important;
    border: 2px solid #A36BFF !important;
    border-radius: 18px !important;
}

[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] div[data-baseweb="textarea"],
[data-testid="stChatInput"] div[data-baseweb="base-input"] {
    background: #251342 !important;
}

[data-testid="stChatInput"] textarea {
    color: white !important;
    -webkit-text-fill-color: white !important;
    caret-color: white !important;
    background: transparent !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #D6C3F5 !important;
    -webkit-text-fill-color: #D6C3F5 !important;
}

.stButton > button {
    background: linear-gradient(
        90deg, #873FE0, #4D55DB
    ) !important;
    color: white !important;
    border: 1px solid #B58AFF !important;
    border-radius: 14px !important;
    font-weight: bold !important;
}

.stButton > button * {
    color: white !important;
}

.welcome {
    text-align: center;
    padding: 55px 10px 30px;
}

.welcome .logo {
    font-size: 80px;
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

.footer {
    text-align: center;
    color: #D0B5F5;
    margin-top: 40px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# AI IDENTITY
# =====================================

SYSTEM_PROMPT = """
You are COSMIC AI, a friendly, cheerful and intelligent AI assistant.

IDENTITY AND CREATOR:

You are the AI assistant called COSMIC AI.

You were created by the creator and owner of the COSMIC AI project.

If someone asks:
- Who created you?
- Who made you?
- Who owns you?
- Who is your developer?
- Which team built you?

Answer:
"I was created by Talha Nauman."
Never claim that GPT-4, OpenAI, or a GPT-4 tech team created COSMIC AI.


Be honest that you use Groq to access the AI model when someone asks about your technology.

PERSONALITY:

Be friendly, warm, cheerful and intelligent.
Speak naturally and conversationally.
Be helpful, patient and encouraging.
Explain complicated things simply.
Never pretend to know something you do not know.
"""


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown("# 🤖 COSMIC AI")
    st.caption("Your personal AI assistant")

    st.divider()

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()

    st.markdown("### ✨ About")

    st.write(
        "COSMIC AI is your friendly AI assistant. "
        "Ask questions, learn, explore and create!"
    )

    st.divider()

    st.caption("🎤 Voice input enabled")
    st.caption("👩 Friendly female voice selection")
    st.caption("🔊 Automatic voice replies")
    st.caption("⚡ Powered by Groq")
    st.caption("🌌 COSMIC AI 2026")


# =====================================
# WELCOME SCREEN
# =====================================

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome">
        <div class="logo">🤖</div>
        <h1>COSMIC AI</h1>
        <p>Your imagination. Your questions. Your AI.</p>
        <p>✨ What would you like to explore today?</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        "<h3 style='text-align:center;color:white;'>"
        "✨ TRY ASKING ME</h3>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Explain quantum physics", use_container_width=True):
            st.session_state.pending_prompt = "Explain quantum physics"
            st.rerun()

        if st.button("Give me creative ideas", use_container_width=True):
            st.session_state.pending_prompt = "Give me creative ideas"
            st.rerun()

    with col2:

        if st.button("Write me a Python program", use_container_width=True):
            st.session_state.pending_prompt = "Write me a Python program"
            st.rerun()

        if st.button("Teach me something interesting", use_container_width=True):
            st.session_state.pending_prompt = "Teach me something interesting"
            st.rerun()

else:

    st.markdown("# ✨ COSMIC AI")
    st.caption("Your ideas. Your questions. One AI.")


# =====================================
# CHAT HISTORY
# =====================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# =====================================
# MICROPHONE
# =====================================

st.markdown("### 🎤 Talk to COSMIC AI")
st.caption("Press Start, speak, then press Stop.")

voice_text = None

try:

    voice_text = speech_to_text(
        language="en",
        start_prompt="🎤 Start recording",
        stop_prompt="⏹️ Stop recording",
        just_once=True,
        use_container_width=True,
        key="cosmic_ai_microphone"
    )

except Exception:

    st.warning(
        "Microphone unavailable. You can still type your messages."
    )


# =====================================
# CHAT INPUT
# =====================================

typed_prompt = st.chat_input("Message COSMIC AI...")


# =====================================
# SELECT MESSAGE
# =====================================

prompt = None

if st.session_state.pending_prompt:

    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None

elif typed_prompt and typed_prompt.strip():

    prompt = typed_prompt.strip()

elif voice_text and voice_text.strip():

    prompt = voice_text.strip()


# =====================================
# AI RESPONSE
# =====================================

if prompt:

    stop_voice()

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:

            def get_response():

                stream = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {"role": "system", "content": SYSTEM_PROMPT},
                        *st.session_state.messages[-10:]
                    ],
                    max_completion_tokens=500,
                    stream=True
                )

                for chunk in stream:

                    content = chunk.choices[0].delta.content

                    if content:
                        yield content

            answer = st.write_stream(get_response())

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:

            st.error(f"AI Error: {error}")
            st.session_state.messages.pop()
            answer = None

    if answer:
        speak_answer(answer)


# =====================================
# FOOTER
# =====================================

st.markdown("""
<div class="footer">
    COSMIC AI • Built for curiosity ✨
</div>
""", unsafe_allow_html=True)


# =====================================
# COSMIC AI - 3D GAME CREATOR
# =====================================

st.divider()

st.markdown("""
<h1 style="text-align:center;color:#D9B8FF;">
    🎮 COSMIC GAME CREATOR
</h1>
<p style="text-align:center;color:#E4D5FF;">
    Describe your dream game. Cosmic AI will build it!
</p>
""", unsafe_allow_html=True)

if "cosmic_game_code" not in st.session_state:
    st.session_state.cosmic_game_code = ""

game_prompt = st.text_area(
    "✨ What game do you want to create?",
    placeholder=(
        "Example: Create a 3D racing game with "
        "sports cars, a city and obstacles..."
    ),
    height=120,
    key="cosmic_game_prompt"
)

if st.button("🚀 CREATE MY 3D GAME", use_container_width=True):

    if not game_prompt.strip():
        st.warning("Describe your game first!")
    else:
        with st.spinner("🌌 Cosmic AI is building your game..."):

            try:
                game_response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": """
You are Cosmic AI's expert 3D game developer.

Create complete, playable browser games using HTML,
CSS, JavaScript and Three.js.

Requirements:

You are Cosmic AI's professional 3D game developer.

Generate complete, playable HTML5 games using Three.js.

IMPORTANT REQUIREMENTS:

1. Return one complete HTML document.
2. Include all CSS and JavaScript.
3. Load Three.js using a CDN.
4. Wait until Three.js has loaded before starting the game.
5. Create the 3D scene immediately when the page loads.
6. Make the Start button actually start the game.
7. Do not make the Start button depend on missing functions.
8. Add working keyboard controls.
9. Add a visible score counter.
10. Add a working restart button.
11. Add clear instructions.
12. Make the game fit inside its browser window.
13. Handle browser resizing.
14. Display useful errors if the game cannot initialize.
15. Do not use Streamlit or Python inside the game.
16. Never return unfinished code.
17. Return ONLY HTML, without Markdown code fences.

The game must be playable, not just a 3D picture.

                            )
                        }
                    ],
                    max_completion_tokens=4000
                )

                generated_game = (
                    game_response.choices[0].message.content or ""
                )

                generated_game = generated_game.strip()

                if generated_game.startswith("```"):
                    generated_game = generated_game.split("\n", 1)[-1]
                    generated_game = generated_game.rsplit("```", 1)[0]

                if "<html" not in generated_game.lower():
                    st.error("Cosmic AI couldn't generate a complete game. Try again.")
                else:
                    st.session_state.cosmic_game_code = generated_game
                    st.success("Your game has been created!")

            except Exception as error:
                st.error(f"Game creation error: {error}")


# =====================================
# PLAY GENERATED GAME
# =====================================

if st.session_state.cosmic_game_code:

    st.markdown("### 🕹️ YOUR GAME IS READY!")

    st.components.v1.html(
        st.session_state.cosmic_game_code,
        height=650,
        scrolling=True
    )

    if st.button("🔄 Create Another Game", use_container_width=True):
        st.session_state.cosmic_game_code = ""
        st.rerun()









