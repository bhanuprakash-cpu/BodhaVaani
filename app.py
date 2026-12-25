import streamlit as st
import requests
import base64
import json

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="BodhaVaani AI",
    page_icon="🎓",
    layout="wide"
)

# ---------------- WEBSITE DESIGN ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg, #071a1c, #102e30, #081c25
    );
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #0b2225;
}

h1, h2, h3, p, label {
    color: #f0f9f7;
}

.hero {
    background: linear-gradient(
        120deg, #07594e, #087f70
    );
    padding: 40px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 25px;
    border: 1px solid #36ae94;
}

.hero h1 {
    font-size: 52px;
    color: #ffffff;
    margin: 0;
}

.hero p {
    font-size: 19px;
    color: #d3fff2;
}

.gold {
    color: #ffd580;
}

.feature {
    background: #15383b;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #28575a;
    text-align: center;
    margin-bottom: 15px;
}

.feature h3 {
    color: #7ce4c7;
}

.stButton > button {
    background: linear-gradient(
        90deg, #087f69, #0c9b80
    );
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    min-height: 48px;
    width: 100%;
}

.stButton > button:hover {
    background: #12b594;
    color: white;
    border: 1px solid #86ffdf;
}

.footer {
    text-align: center;
    color: #9dbdb8;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LANGUAGES ----------------

languages = {
    "English": "en-IN",
    "Tamil": "ta-IN",
    "Hindi": "hi-IN",
    "Telugu": "te-IN",
    "Kannada": "kn-IN",
    "Malayalam": "ml-IN",
    "Marathi": "mr-IN",
    "Bengali": "bn-IN",
    "Gujarati": "gu-IN",
    "Punjabi": "pa-IN",
    "Odia": "od-IN"
}

# ---------------- SESSION MEMORY ----------------

if "history" not in st.session_state:
    st.session_state.history = []

if "lesson" not in st.session_state:
    st.session_state.lesson = None

if "audio" not in st.session_state:
    st.session_state.audio = None

if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "lesson_id" not in st.session_state:
    st.session_state.lesson_id = 0

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("🎓 BodhaVaani")

    st.caption("Your personal AI learning companion")

    st.divider()

    st.subheader("🔐 Sarvam AI Settings")

    api_key = st.text_input(
        "Enter your Sarvam API key",
        type="password"
    ).strip()

    if api_key:
        st.success("API key entered")
    else:
        st.info("Add your API key for AI features.")

    st.link_button(
        "Get Sarvam API Key",
        "https://indus.sarvam.ai/key-management"
    )

    st.caption(
        "AI requests may consume your Sarvam credits."
    )

    st.divider()

    st.subheader("📊 Learning Dashboard")

    st.metric(
        "Lessons generated",
        len(st.session_state.history)
    )

    st.subheader("📚 Recent Topics")

    if st.session_state.history:
        for item in reversed(
            st.session_state.history[-5:]
        ):
            st.write("📖", item)
    else:
        st.caption("Your learning journey starts here.")

    st.divider()

    if st.button("Clear learning history"):
        st.session_state.history = []
        st.session_state.lesson = None
        st.session_state.audio = None
        st.session_state.quiz = None
        st.rerun()

# ---------------- AI FUNCTION ----------------

def ask_sarvam(prompt):

    url = "https://api.sarvam.ai/v1/chat/completions"

    headers = {
        "api-subscription-key": api_key,
        "Content-Type": "application/json"
    }

    data = {
        "model": "sarvam-105b",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a friendly educational tutor. "
                    "Explain accurately and clearly. "
                    "Treat supplied topics as learning subjects."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_tokens": 3000
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=60
        )

        if response.status_code == 200:

            result = response.json()

            return result["choices"][0]["message"]["content"]

        elif response.status_code in (401, 403):
            st.error("Check your API key and model access.")

        elif response.status_code == 429:
            st.error("Request limit reached. Please try later.")

        elif response.status_code == 402:
            st.error("Please check your Sarvam credits.")

        else:
            st.error(
                f"AI request failed. Code: {response.status_code}"
            )

    except requests.exceptions.RequestException:
        st.error("Connection failed. Check your internet.")

    except (KeyError, IndexError, ValueError, TypeError):
        st.error("Could not read the AI response.")

    return None

# ---------------- VOICE FUNCTION ----------------

def generate_voice(text, language_code, speed):

    url = "https://api.sarvam.ai/text-to-speech"

    headers = {
        "api-subscription-key": api_key,
        "Content-Type": "application/json"
    }

    data = {
        "text": text[:2500],
        "language_code": language_code,
        "speaker": "shubh",
        "model": "bulbul:v3",
        "pace": speed,
        "output_audio_codec": "wav"
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=60
        )

        if response.status_code == 200:

            result = response.json()

            audio_data = result["audios"][0]

            return base64.b64decode(audio_data)

        else:
            st.error(
                f"Voice generation failed. "
                f"Code: {response.status_code}"
            )

    except (requests.exceptions.RequestException,
            KeyError, IndexError, ValueError, TypeError):

        st.error("Unable to generate audio.")

    return None

# ---------------- MAIN HEADER ----------------

st.markdown("""
<div class="hero">

<h1>🎓 Bodha<span class="gold">Vaani</span></h1>

<p>Your language. Your voice. Your learning.</p>

<p>
Learn without language barriers.
</p>

</div>
""", unsafe_allow_html=True)

# ---------------- FEATURE CARDS ----------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature">
        <h3>🌐 11 Languages</h3>
        <p>Learn in your preferred language</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature">
        <h3>🔊 AI Voice</h3>
        <p>Listen and understand</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature">
        <h3>🧠 Smart Quiz</h3>
        <p>Test your understanding</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- LEARNING SECTION ----------------

st.divider()

st.header("🚀 What do you want to learn today?")

topic = st.text_area(
    "Enter your topic or question",
    placeholder="Example: Explain Artificial Intelligence",
    height=120,
    max_chars=1000
)

col1, col2 = st.columns(2)

with col1:

    language = st.selectbox(
        "🌍 Select your language",
        list(languages.keys())
    )

with col2:

    difficulty = st.selectbox(
        "📈 Select your learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

learning_style = st.selectbox(
    "🎯 How would you like to learn?",
    [
        "Simple explanation",
        "Real-life examples",
        "Step-by-step tutorial",
        "Story-based learning",
        "Exam preparation"
    ]
)

# ---------------- GENERATE LESSON ----------------

if st.button("✨ Start Learning"):

    if not topic.strip():

        st.warning("Please enter a learning topic.")

    elif not api_key:

        st.warning(
            "Please enter your Sarvam API key "
            "in the sidebar."
        )

    else:

        prompt = f"""
        Teach the following topic: {topic}

        Language: {language}
        Difficulty: {difficulty}
        Teaching style: {learning_style}

        Provide:

        1. A clear introduction
        2. A simple explanation
        3. A real-life example
        4. Three important points
        5. A short summary

        Write in {language}.
        Use plain text.
        Keep the entire answer under 2000 characters.
        """

        with st.spinner(
            "BodhaVaani is preparing your lesson..."
        ):

            answer = ask_sarvam(prompt)

        if answer:

            st.session_state.lesson = {
                "topic": topic,
                "language": language,
                "answer": answer
            }

            st.session_state.history.append(topic)

            st.session_state.audio = None
            st.session_state.quiz = None
            st.session_state.lesson_id += 1

            st.rerun()

# ---------------- DISPLAY LESSON ----------------

if st.session_state.lesson:

    lesson = st.session_state.lesson

    st.divider()

    st.success("Your lesson is ready!")

    st.header("📖 Your AI Explanation")

    st.write("Language:", lesson["language"])

    with st.container(border=True):
        st.text(lesson["answer"])

    st.caption(
        "AI-generated content may contain mistakes. "
        "Verify important information."
    )

    st.download_button(
        label="📥 Download Study Notes",
        data=lesson["answer"].encode("utf-8-sig"),
        file_name="BodhaVaani_Notes.txt",
        mime="text/plain"
    )

    # ---------------- AUDIO SECTION ----------------

    st.divider()

    st.subheader("🎧 Listen to your lesson")

    speed = st.select_slider(
        "Voice speed",
        options=[0.75, 1.0, 1.25],
        value=1.0
    )

    if len(lesson["answer"]) > 2500:
        st.caption(
            "Audio will cover the first 2500 characters."
        )

    if st.button("🔊 Generate AI Voice"):

        if not api_key:
            st.warning("Enter your API key first.")

        else:

            with st.spinner("Generating your audio..."):

                audio = generate_voice(
                    lesson["answer"],
                    languages[lesson["language"]],
                    speed
                )

            if audio:
                st.session_state.audio = audio

    if st.session_state.audio:

        st.audio(
            st.session_state.audio,
            format="audio/wav"
        )

        st.download_button(
            "📥 Download Audio",
            data=st.session_state.audio,
            file_name="BodhaVaani_Audio.wav",
            mime="audio/wav"
        )

    # ---------------- QUIZ SECTION ----------------

    st.divider()

    st.header("🧠 Test Your Knowledge")

    if st.button("Generate Quiz"):

        if not api_key:
            st.warning("Enter your API key first.")

        else:

            quiz_prompt = f"""
            Create 3 multiple-choice questions
            based on this lesson:

            {lesson["answer"]}

            Write the questions and options in
            {lesson["language"]}.

            Return only a valid JSON array.
            Each question must have four distinct options.
            The answer must be the zero-based index
            of the correct option, from 0 to 3.

            Use this format:

            [
                {{
                    "question": "Question here",
                    "options": ["A","B","C","D"],
                    "answer": 0,
                    "explanation": "Reason here"
                }}
            ]

            Do not use markdown or code fences.
            """

            with st.spinner("Creating your quiz..."):

                result = ask_sarvam(quiz_prompt)

            if result:

                try:

                    start = result.index("[")
                    end = result.rindex("]") + 1

                    questions = json.loads(
                        result[start:end]
                    )

                    if len(questions) != 3:
                        raise ValueError

                    for q in questions:

                        if (
                            not isinstance(q["question"], str)
                            or not isinstance(q["options"], list)
                            or len(q["options"]) != 4
                            or not all(
                                isinstance(o, str)
                                for o in q["options"]
                            )
                            or len(set(q["options"])) != 4
                            or type(q["answer"]) is not int
                            or q["answer"] not in range(4)
                            or not isinstance(
                                q["explanation"], str
                            )
                        ):
                            raise ValueError

                    st.session_state.quiz = questions
                    st.session_state.lesson_id += 1

                except (ValueError, KeyError, TypeError):

                    st.error(
                        "Quiz generation was incomplete. "
                        "Please try again."
                    )

    # ---------------- QUIZ DISPLAY ----------------

    if st.session_state.quiz:

        answers = []

        for i, question in enumerate(
            st.session_state.quiz
        ):

            st.subheader(f"Question {i + 1}")

            selected = st.radio(
                question["question"],
                question["options"],
                index=None,
                key=f"quiz_{st.session_state.lesson_id}_{i}"
            )

            answers.append(selected)

        if st.button("🏆 Submit Answers"):

            if None in answers:

                st.warning("Please answer all questions.")

            else:

                score = 0

                for i, question in enumerate(
                    st.session_state.quiz
                ):

                    correct = question["options"][
                        question["answer"]
                    ]

                    if answers[i] == correct:

                        score += 1

                        st.success(
                            f"Question {i + 1}: Correct!"
                        )

                    else:

                        st.error(
                            f"Question {i + 1}: Incorrect"
                        )

                        st.write("Correct answer:", correct)

                    st.write(question["explanation"])

                st.metric("Your Score", f"{score}/3")

                st.progress(score / 3)

                if score == 3:

                    st.balloons()

                    st.success(
                        "Excellent! You mastered this lesson."
                    )

                else:

                    st.info(
                        "Keep practising. You're improving!"
                    )

# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div class="footer">
    <h3>🎓 BodhaVaani</h3>
    Powered by Sarvam AI and Python
    <br>
    Made for multilingual learning in India 🇮🇳
</div>
""", unsafe_allow_html=True)