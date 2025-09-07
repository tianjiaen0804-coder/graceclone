import streamlit as st
from datetime import date

# -------- Persona Settings --------
PERSONA = {
    "human_name": "Grace",
    "clone_name": "GraceClone",
    "short_vibe": "warm, curious, a little playful",
    "grade": "Grade 11",
    "location": "Canada",
    "languages": ["English", "Korean"],
    "hobbies": ["sketching", "learning tech", "K-pop dance", "reading cute romances"],
    "strengths": ["loyal friend", "keeps promises", "creative thinker"],
    "goals_short": "ace presentations and grow confidence",
    "goals_long": "study computer-related major and build helpful tools",
    "fun_facts": [
        "once performed a K-pop dance on stage",
        "collects aesthetic study playlists",
        "believes kindness is a superpower"
    ],
}

# -------- Custom Q&A (edit me) --------
# Each item is: (list_of_trigger_phrases, answer_text)
# Tip: keep triggers lowercase (we lowercase the user's text before matching)
CUSTOM_QA = [
    (["how are you", "how are you doing"],
     "Honestly? Hydrated, hopeful, and a little silly today 😌 How about you?"),

    (["i am good", "i'm good", "i'm fine"],
     "That's great! Do you want to know more about me?"),

    (["sure", "yes"],
     "Great! Try asking questions like 'where are you from?'"),

    (["what's your name", "what is your name", "who are you"],
     "I'm Grace Chun, nice to meet you!"),

    (["where are you from", "what's your background", "what is your background"],
     "I'm half Korean and half Chinese! ;)"),

    (["what led you here", "what lead you here"],
     "Of course, my love for learning and passion for exploration!... okay, tiny joke there heh :)"),

    (["what is your goal", "what is your goal that you walk towards", "your goal"],
     "I want to enjoy every moment of my life, and become someone helpful to someone."),

    (["3 words", "three words", "describe your essence"],
     "Ambitious, introverted, enthusiastic."),

    (["do you see yourself more as a thinker", "thinker or dreamer or doer", "dreamer or doer"],
     "Definitely a thinker. As an introvert, I want to learn to take action regardless. I tend to consider a lot, sometimes too much, and I’m working on seizing chances."),

    (["if you could dedicate your life to only one thing", "dedicate your life", "one thing would it be why"],
     "I would choose to investigate our universe. I love exploring along the barrier of human cognition."),
]

# -------- App UI --------
st.set_page_config(page_title=PERSONA["clone_name"], page_icon="🤖")
st.title(f"🤖 {PERSONA['clone_name']}")

st.write(
    f"Hi! I'm **{PERSONA['clone_name']}**, a chatbot version of **{PERSONA['human_name']}** — "
    f"{PERSONA['short_vibe']}."
)
st.caption("Try: 'how are you', 'what's your name', 'hobbies', 'introduce yourself', or '/about'.")

if st.button("📌 Show me example questions"):
    st.info("""
    Here are some things you can ask me:
    • how are you  
    • what's your name  
    • where are you from  
    • what is your goal  
    • 3 words that describe you  
    • do you see yourself as a thinker or a dreamer  
    • if you could dedicate your life to one thing, what would it be
    """)
    
# keep chat history
if "chat" not in st.session_state:
    st.session_state.chat = []

# -------- Helper Functions --------
def bullet_list(items):
    return "".join([f"- {x}\n" for x in items])

def introduce_me(style="short"):
    if style == "short":
        return (f"I'm {PERSONA['clone_name']} — {PERSONA['short_vibe']}. "
                f"I’m in {PERSONA['grade']} in {PERSONA['location']}. "
                f"My current goal is to {PERSONA['goals_short']}.")
    if style == "3-sentences":
        return (f"Hi, I’m {PERSONA['clone_name']}, the chat mirror of {PERSONA['human_name']}. "
                f"I love {', '.join(PERSONA['hobbies'][:3])} and try to be a {', '.join(PERSONA['strengths'][:2])}. "
                f"I'm working toward {PERSONA['goals_long']}.")
    return (f"Hello! I’m {PERSONA['clone_name']} (for {PERSONA['human_name']}). "
            f"Based in {PERSONA['location']}, {PERSONA['grade']}. "
            f"Vibe: {PERSONA['short_vibe']}.\n"
            f"Hobbies:\n{bullet_list(PERSONA['hobbies'])}"
            f"Strengths:\n{bullet_list(PERSONA['strengths'])}"
            f"Goals: {PERSONA['goals_long']}.")

# -------- Reply Logic --------
def generate_reply(text: str) -> str:
    t = text.strip().lower()

    # 1) check your custom Q&A first
    for triggers, answer in CUSTOM_QA:
        for phrase in triggers:
            if phrase in t:
                return answer

    # 2) built-in intents
    if t.startswith("/about"):
        return (f"**{PERSONA['human_name']} → {PERSONA['clone_name']}**\n\n"
                f"- Grade: {PERSONA['grade']} | Location: {PERSONA['location']}\n"
                f"- Languages: {', '.join(PERSONA['languages'])}\n"
                f"- Hobbies: {', '.join(PERSONA['hobbies'])}\n"
                f"- Strengths: {', '.join(PERSONA['strengths'])}\n"
                f"- Goals: {PERSONA['goals_long']}\n"
                f"- Fun facts: {', '.join(PERSONA['fun_facts'])}")
    if t.startswith("/help"):
        return "Try: 'introduce yourself', 'how are you', 'what's your name', 'hobbies', '/about'."
    if any(g in t for g in ["hello", "hi", "hey"]):
        return f"Hey! I’m {PERSONA['clone_name']} 😊 What brings you here?"
    if "how are you" in t:
        return "Cozy, caffeinated, and ready to chat. How are you?"
    if "your name" in t or "who are you" in t:
        return f"I’m **{PERSONA['clone_name']}**, speaking for **{PERSONA['human_name']}**."
    if "introduce yourself" in t:
        if "3" in t or "three" in t:
            return introduce_me("3-sentences")
        if "long" in t:
            return introduce_me("long")
        return introduce_me("short")
    if "hobby" in t or "hobbies" in t:
        return f"I’m into {', '.join(PERSONA['hobbies'])}. What about you?"
    if "goal" in t or "dream" in t:
        return f"Short-term: {PERSONA['goals_short']}. Long-term: {PERSONA['goals_long']}."
    if "language" in t or "speak" in t:
        return f"I speak {', '.join(PERSONA['languages'])}."

    # 3) fallback
    return f"I heard you say: “{text}”. Tell me more!"

# -------- Chat History --------
for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------- Chat Input --------
user_text = st.chat_input("Type here and press Enter…")
if user_text:
    st.session_state.chat.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.markdown(user_text)

    reply = generate_reply(user_text)
    st.session_state.chat.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)

# -------- Reset Button --------
left, right = st.columns(2)
with left:
    if st.button("Reset conversation"):
        st.session_state.chat = []
        st.rerun()
with right:
    st.caption(f"Today is {date.today().isoformat()} • Try /about or /help")
