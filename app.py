import streamlit as st
import random

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Music History Challenge",
    page_icon="🎵"
)

# --------------------------------------------------
# QUESTION BANK
# --------------------------------------------------
QUESTIONS = [
    # BAROQUE
    {
        "question": "Which composer belongs to the Baroque period?",
        "options": ["Bach", "Beethoven", "Debussy", "Adele"],
        "answer": "Bach",
        "explanation": "Johann Sebastian Bach was a famous Baroque composer."
    },
    {
        "question": "Which instrument was commonly used in Baroque music?",
        "options": ["Harpsichord", "Electric Guitar", "Synthesizer", "Drum Machine"],
        "answer": "Harpsichord",
        "explanation": "The harpsichord was widely used during the Baroque period."
    },
    {
        "question": "Who composed The Four Seasons?",
        "options": ["Vivaldi", "Mozart", "Beethoven", "Chopin"],
        "answer": "Vivaldi",
        "explanation": "Antonio Vivaldi composed The Four Seasons."
    },
    {
        "question": "Baroque music is often described as:",
        "options": ["Ornate and decorative", "Minimalist", "Electronic", "Silent"],
        "answer": "Ornate and decorative",
        "explanation": "Baroque music is known for elaborate ornamentation."
    },

    # CLASSICAL
    {
        "question": "Which composer is associated with the Classical period?",
        "options": ["Mozart", "Bach", "Chopin", "Taylor Swift"],
        "answer": "Mozart",
        "explanation": "Mozart was one of the leading Classical composers."
    },
    {
        "question": "The Classical period emphasized:",
        "options": ["Balance and clarity", "Extreme emotion", "Heavy amplification", "Improvisation"],
        "answer": "Balance and clarity",
        "explanation": "Classical music focused on structure and clarity."
    },
    {
        "question": "Which period came immediately after Baroque?",
        "options": ["Classical", "Romantic", "20th Century", "Contemporary"],
        "answer": "Classical",
        "explanation": "The Classical period followed the Baroque period."
    },
    {
        "question": "Which composer wrote Eine kleine Nachtmusik?",
        "options": ["Mozart", "Bach", "Debussy", "Handel"],
        "answer": "Mozart",
        "explanation": "Mozart composed Eine kleine Nachtmusik."
    },

    # ROMANTIC
    {
        "question": "Which composer belongs to the Romantic period?",
        "options": ["Chopin", "Mozart", "Bach", "Handel"],
        "answer": "Chopin",
        "explanation": "Chopin was a key Romantic composer."
    },
    {
        "question": "Romantic music is known for:",
        "options": ["Strong emotions", "Simple rhythms only", "Electronic sounds", "Strict balance"],
        "answer": "Strong emotions",
        "explanation": "Romantic composers focused on emotion and expression."
    },
    {
        "question": "Which instrument became very popular during the Romantic period?",
        "options": ["Piano", "Recorder", "Lute", "Synthesizer"],
        "answer": "Piano",
        "explanation": "The piano was central to Romantic music."
    },
    {
        "question": "Which composer wrote many piano pieces and nocturnes?",
        "options": ["Chopin", "Haydn", "Bach", "Handel"],
        "answer": "Chopin",
        "explanation": "Chopin is famous for his piano works."
    },

    # 20TH CENTURY
    {
        "question": "Which style became popular in the 20th century?",
        "options": ["Jazz", "Gregorian Chant", "Madrigal", "Suite"],
        "answer": "Jazz",
        "explanation": "Jazz became one of the most influential styles of the 20th century."
    },
    {
        "question": "Which invention changed music recording in the 20th century?",
        "options": ["Microphone", "Harpsichord", "Lute", "Recorder"],
        "answer": "Microphone",
        "explanation": "Microphones transformed recording and performance."
    },
    {
        "question": "Which technology is commonly used in contemporary music production?",
        "options": ["Digital Audio Workstation", "Lute", "Recorder", "Harpsichord"],
        "answer": "Digital Audio Workstation",
        "explanation": "DAWs are used to create and edit music today."
    },
    {
        "question": "Which genre often uses electronic instruments and computers?",
        "options": ["Electronic Dance Music", "Baroque Concerto", "Opera Buffa", "Gregorian Chant"],
        "answer": "Electronic Dance Music",
        "explanation": "EDM relies heavily on electronic technology."
    },
    {
        "question": "What does a composer do?",
        "options": ["Writes music", "Repairs instruments", "Sells tickets", "Conducts experiments"],
        "answer": "Writes music",
        "explanation": "A composer creates original musical works."
    },
    {
        "question": "Which family does the violin belong to?",
        "options": ["Strings", "Woodwind", "Brass", "Percussion"],
        "answer": "Strings",
        "explanation": "The violin is a string instrument."
    },
    {
        "question": "Which period is the most recent?",
        "options": ["Contemporary", "Baroque", "Classical", "Romantic"],
        "answer": "Contemporary",
        "explanation": "Contemporary music refers to present-day music."
    },
    {
        "question": "What is tempo?",
        "options": ["Speed of the music", "Volume", "Pitch", "Instrument type"],
        "answer": "Speed of the music",
        "explanation": "Tempo tells us how fast or slow music should be played."
    }
]

QUIZ_LENGTH = 15

# --------------------------------------------------
# FUNCTIONS
# --------------------------------------------------
def reset_game():
    st.session_state.score = 0
    st.session_state.question_index = 0
    st.session_state.answered = False
    st.session_state.question_order = random.sample(
        range(len(QUESTIONS)),
        QUIZ_LENGTH
    )

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "score" not in st.session_state:
    reset_game()

# --------------------------------------------------
# CURRENT QUESTION
# --------------------------------------------------
current_idx = st.session_state.question_order[
    st.session_state.question_index
]
q = QUESTIONS[current_idx]

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.title("🎵 Music History Challenge")
st.write("Can you score 150 points and become a Music History Master?")

col1, col2 = st.columns(2)

with col1:
    st.metric("⭐ Score", st.session_state.score)

with col2:
    st.metric(
        "Question",
        f"{st.session_state.question_index + 1}/{QUIZ_LENGTH}"
    )

st.divider()

# --------------------------------------------------
# QUIZ
# --------------------------------------------------
if st.session_state.question_index < QUIZ_LENGTH:

    st.subheader(q["question"])

    answer = st.radio(
        "Choose your answer:",
        q["options"],
        key=f"q{st.session_state.question_index}"
    )

    if not st.session_state.answered:

        if st.button("Submit Answer"):

            st.session_state.answered = True

            if answer == q["answer"]:
                st.session_state.score += 10
                st.success("✅ Correct! +10 points")
            else:
                st.error(f"❌ Incorrect. Correct answer: {q['answer']}")

            st.info(q["explanation"])

    else:

        if st.button("Next Question"):
            st.session_state.question_index += 1
            st.session_state.answered = False
            st.rerun()

# --------------------------------------------------
# RESULTS
# --------------------------------------------------
else:

    st.balloons()

    st.header("🏆 Quiz Complete!")

    percentage = (st.session_state.score / 150) * 100

    st.subheader(f"Final Score: {st.session_state.score}/150")

    if percentage >= 90:
        st.success("🎖️ Music History Master")
    elif percentage >= 75:
        st.success("🎖️ Composer Detective")
    elif percentage >= 50:
        st.success("🎖️ Music Explorer")
    else:
        st.info("🎵 Keep practising and try again!")

    if st.button("🔄 Play Again"):
        reset_game()
        st.rerun()
