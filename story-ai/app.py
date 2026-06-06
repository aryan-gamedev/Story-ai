import streamlit as st
from groq import Groq
from fpdf import FPDF
from gtts import gTTS
import urllib.parse
import re

# ======================================================
# PAGE CONFIG
# ======================================================

st.set_page_config(
    page_title="Story.AI",
    page_icon="📖",
    layout="wide"
)

# ======================================================
# SESSION STATE
# ======================================================

if "generated_story" not in st.session_state:
    st.session_state.generated_story = ""

if "full_story" not in st.session_state:
    st.session_state.full_story = ""

if "hero" not in st.session_state:
    st.session_state.hero = ""

if "villain" not in st.session_state:
    st.session_state.villain = ""

if "place" not in st.session_state:
    st.session_state.place = ""

if "generated" not in st.session_state:
    st.session_state.generated = False

if "story_history" not in st.session_state:
    st.session_state.story_history = []

# ======================================================
# CUSTOM CSS
# ======================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 55px;
    font-weight: bold;
    color: white;
}

.sub-title {
    text-align: center;
    font-size: 22px;
    color: #cbd5e1;
}

.story-box {
    padding: 30px;
    border-radius: 18px;
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    color: white;
    font-size: 18px;
    line-height: 1.9;
    margin-top: 20px;
}

.stButton>button {
    background: linear-gradient(90deg,#ff416c,#ff4b2b);
    color: white;
    border-radius: 12px;
    height: 52px;
    width: 100%;
    border: none;
    font-size: 18px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# ======================================================
# GROQ API
# ======================================================
import os
from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ======================================================
# RANDOM TOPICS
# ======================================================

random_topics = [
    "Time Travel",
    "Zombie Attack",
    "Haunted School",
    "Alien Planet",
    "Magic Book",
    "Lost Kingdom",
    "Secret Laboratory",
    "Dark Forest",
    "Dangerous Mission",
    "Parallel Universe"
]

# ======================================================
# TITLE
# ======================================================

st.markdown(
    "<div class='main-title'>📖 Story.AI</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='sub-title'>AI Powered Story Generator using Prompt Engineering</div>",
    unsafe_allow_html=True
)

# ======================================================
# SIDEBAR
# ======================================================

st.sidebar.title("⚙️ Story Settings")

st.sidebar.markdown("### 🚀 Made by Aryan Sharma")

# ======================================================
# INPUTS
# ======================================================

topic = st.text_input("📌 Enter Story Topic")

# ======================================================
# SURPRISE ME
# ======================================================

if st.button("🎲 Surprise Me"):

    import random

    topic = random.choice(random_topics)

    st.session_state.random_topic = topic

    st.rerun()

if "random_topic" in st.session_state:
    topic = st.session_state.random_topic

# ======================================================
# GENRES
# ======================================================

genres = st.multiselect(
    "🎭 Select Genre(s)",
    [
        "Horror 👻",
        "Comedy 😂",
        "Romantic ❤️",
        "Rom-Com 💕😂",
        "Action 🔥",
        "Fantasy 🧙",
        "Adventure 🗺️",
        "Thriller 😱",
        "Mystery 🕵️",
        "Sci-Fi 🚀"
    ]
)

# ======================================================
# LANGUAGE
# ======================================================

language = st.selectbox(
    "🌐 Select Language",
    ["English", "Hindi", "Hinglish"]
)

# ======================================================
# STORY LENGTH
# ======================================================

length = st.selectbox(
    "📏 Story Length",
    ["Short", "Medium", "Long"]
)

# ======================================================
# PLOT TWIST
# ======================================================

plot_twist = st.checkbox("😱 Add Plot Twist")

# ======================================================
# STORY LOGIC
# ======================================================

line_instruction = ""

if length == "Short":
    line_instruction = "Keep the story within 15 lines."

elif length == "Medium":
    line_instruction = "Keep the story within 30 lines."

else:
    line_instruction = "Write a detailed long story with chapters."

twist_instruction = ""

if plot_twist:
    twist_instruction = "Add a shocking plot twist at the end."

# ======================================================
# GENERATE STORY
# ======================================================

if st.button("✨ Generate Story"):

    if topic == "":
        st.warning("Please enter a topic.")

    elif len(genres) == 0:
        st.warning("Please select at least one genre.")

    else:

        genre_text = ", ".join(genres)

        prompt = f"""
        Act as a professional storyteller.

        First generate:
        1. A realistic hero name
        2. A powerful villain name
        3. A suitable story location

        according to the genre and story setting.

        Then generate a cinematic title.

        Then write a {genre_text} story on "{topic}".

        Language: {language}

        {line_instruction}

        {twist_instruction}

        Blend all genres naturally.

        Add:
        - suspense
        - emotions
        - dialogues
        - cinematic scenes

        IMPORTANT:
        Start the output EXACTLY in this format:

        Hero: <hero name>
        Villain: <villain name>
        Location: <location>

        Then write the story.
        """

        try:

            with st.spinner("Generating Amazing Story... ✨"):

                response = client.chat.completions.create(
                    messages=[
                        {
                            "role": "user",
                            "content": prompt,
                        }
                    ],
                    model="llama-3.1-8b-instant",
                )

                story = response.choices[0].message.content

                # ======================================================
                # EXTRACT HERO / VILLAIN / LOCATION
                # ======================================================

                hero_match = re.search(
                    r"Hero:\s*(.*)",
                    story
                )

                villain_match = re.search(
                    r"Villain:\s*(.*)",
                    story
                )

                location_match = re.search(
                    r"Location:\s*(.*)",
                    story
                )

                hero = (
                    hero_match.group(1)
                    if hero_match else "Unknown Hero"
                )

                villain = (
                    villain_match.group(1)
                    if villain_match else "Unknown Villain"
                )

                place = (
                    location_match.group(1)
                    if location_match else "Unknown Location"
                )

                st.session_state.generated_story = story

                st.session_state.full_story = story

                st.session_state.hero = hero

                st.session_state.villain = villain

                st.session_state.place = place

                st.session_state.generated = True

                st.session_state.story_history.append(story)

        except Exception as e:

            st.error(f"Error: {e}")

# ======================================================
# SHOW STORY
# ======================================================

if st.session_state.generated:

    # ======================================================
    # IMAGE
    # ======================================================

    image_prompt = urllib.parse.quote(
        f"Cinematic movie poster of {topic}"
    )

    image_url = f"https://image.pollinations.ai/prompt/{image_prompt}"

    st.image(image_url, use_container_width=True)

    # ======================================================
    # CHARACTER INFO
    # ======================================================

    st.info(
        f"🦸 Hero: {st.session_state.hero} | "
        f"😈 Villain: {st.session_state.villain} | "
        f"🌍 Location: {st.session_state.place}"
    )

    # ======================================================
    # STORY
    # ======================================================

    st.markdown(
        f"""
        <div class='story-box'>
        {st.session_state.full_story}
        </div>
        """,
        unsafe_allow_html=True
    )

    # ======================================================
    # STORY CHOICE SYSTEM
    # ======================================================

    st.markdown("## 🎮 Choose What Happens Next")

    choice = st.radio(
        "Select an action:",
        [
            "🚪 Open the Door",
            "🏃 Run Away",
            "⚔️ Fight the Villain"
        ]
    )

    if st.button("▶ Continue With Choice"):

        choice_prompt = f"""
        Continue this story naturally.

        Current story:
        {st.session_state.full_story}

        User selected:
        {choice}

        Continue from where the story ended.
        Do not restart the story.
        """

        choice_response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": choice_prompt,
                }
            ],
            model="llama-3.1-8b-instant",
        )

        new_story = (
            choice_response.choices[0].message.content
        )

        st.session_state.full_story += (
            "\n\n" + new_story
        )

        st.rerun()

    # ======================================================
    # CONTINUE STORY
    # ======================================================

    if st.button("📖 Continue Story"):

        continue_prompt = f"""
        Continue this story naturally.

        Story:
        {st.session_state.full_story}

        Continue from the ending.
        Do not restart.
        """

        continue_response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": continue_prompt,
                }
            ],
            model="llama-3.1-8b-instant",
        )

        continued_story = (
            continue_response.choices[0].message.content
        )

        st.session_state.full_story += (
            "\n\n" + continued_story
        )

        st.rerun()

    # ======================================================
    # TRANSLATE
    # ======================================================

    st.markdown("## 🌐 Translate Story")

    translate_language = st.selectbox(
        "Translate To",
        ["Hindi", "English", "Hinglish"]
    )

    if st.button("🌐 Translate Story"):

        translate_prompt = f"""
        Translate this story into {translate_language}:

        {st.session_state.full_story}
        """

        translation_response = (
            client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": translate_prompt,
                    }
                ],
                model="llama-3.1-8b-instant",
            )
        )

        translated_story = (
            translation_response.choices[0].message.content
        )

        st.success(translated_story)

    # ======================================================
    # VOICE NARRATION
    # ======================================================

    st.markdown("## 🎤 AI Voice Narration")

    voice_lang = "en"

    if language == "Hindi":
        voice_lang = "hi"

    tts = gTTS(
        text=st.session_state.full_story,
        lang=voice_lang
    )

    tts.save("story.mp3")

    audio_file = open("story.mp3", "rb")

    st.audio(
        audio_file.read(),
        format="audio/mp3"
    )

    # ======================================================
    # PROMPT VIEWER
    # ======================================================

    with st.expander("🧠 View AI Prompt"):
        st.code(prompt)

    # ======================================================
    # TXT DOWNLOAD
    # ======================================================

    st.download_button(
        label="⬇️ Download TXT",
        data=st.session_state.full_story,
        file_name="story.txt",
        mime="text/plain"
    )

    # ======================================================
    # PDF DOWNLOAD
    # ======================================================

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", "B", 24)

    pdf.cell(
        200,
        20,
        "PromptStory AI",
        ln=True,
        align="C"
    )

    pdf.ln(10)

    pdf.set_font("Arial", size=12)

    pdf.multi_cell(
        0,
        10,
        st.session_state.full_story
    )

    pdf.output("story_book.pdf")

    with open("story_book.pdf", "rb") as file:

        st.download_button(
            label="📖 Download Story Book PDF",
            data=file,
            file_name="story_book.pdf",
            mime="application/pdf"
        )

# ======================================================
# STORY HISTORY
# ======================================================

if len(st.session_state.story_history) > 0:

    st.markdown("## 📚 Story History")

    for i, s in enumerate(
        reversed(st.session_state.story_history[-5:])
    ):

        with st.expander(f"Story {i+1}"):

            st.write(s)