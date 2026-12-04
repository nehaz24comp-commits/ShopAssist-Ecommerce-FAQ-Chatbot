
import streamlit as st
from chatbot import get_response

st.set_page_config(
    page_title="ShopAssist - FAQ Chatbot",
    page_icon="🛍️",
    layout="wide"
)


# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>

/* Common chat message styling */
div[data-testid="stChatMessage"] {
    padding: 16px 20px;
    border-radius: 16px;
    margin-bottom: 14px;
    border: 1px solid #E4E0EF;
}

/* User message */
div[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-user"]
) {
    background-color: #E7E2F5;
}

/* Assistant message */
div[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) {
    background-color: #FFFFFF;
}

/* Chat input */
div[data-testid="stChatInput"] textarea {
    background-color: #FFFFFF;
    border: 1px solid #D8D3E8;
    border-radius: 14px;
    color: #292638;
}

/* Input focus */
div[data-testid="stChatInput"] textarea:focus {
    border-color: #89977A;
    box-shadow: 0 0 0 1px #89977A;
}

/* Chatbot card */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: rgba(255, 255, 255, 0.82);
    border: 1px solid #E2DCEC;
    border-radius: 22px;
    padding: 22px;
    box-shadow: 0 10px 30px rgba(65, 55, 90, 0.07);
}

/* Main application background */
.stApp {
    background-color: #F1EFF8;
}

/* Main content width and spacing */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Headings */
h1, h2, h3 {
    color: #292638 !important;
}

/* Regular text */
p {
    color: #625F70;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: rgba(255, 255, 255, 0.75);
    border: 1px solid #E4E0ED;
    border-radius: 16px;
    padding: 12px;
    margin-bottom: 12px;
}

/* Chat input area */
[data-testid="stChatInput"] {
    background-color: #FFFFFF;
    border: 1px solid #DCD5EA;
    border-radius: 18px;
}

[data-testid="stChatInput"] textarea {
    color: #292638;
}

/* Hide Streamlit's default header */
header[data-testid="stHeader"] {
    background-color: transparent;
}

/* FAQ suggestion buttons */
[data-testid="stButton"] button {
    border: 1px solid #C8CEBC;
    border-radius: 14px;
    background-color: #FFFFFF;
    color: #343344;
    font-weight: 500;
    padding: 12px 8px;
    transition: all 0.2s ease;
}

/* Hover effect */
[data-testid="stButton"] button:hover {
    background-color: #E5EBD9;
    border-color: #89977A;
    color: #35432F;
    transform: translateY(-2px);
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------- MAIN LAYOUT ----------------

left_col, right_col = st.columns([0.9, 1.4], gap="large")


# ---------------- LEFT SECTION ----------------

with left_col:

    st.markdown(
        """
        <div style="
            display: flex;
            align-items: center;
            gap: 14px;
            padding: 15px 22px;
            border: 1.5px solid #D8D3E8;
            border-radius: 14px;
            background-color: rgba(255,255,255,0.45);
            width: fit-content;
            margin-bottom: 35px;
        ">
            <span style="font-size: 55px;">🛍️</span>
            <span style="
                font-size: 48px;
                font-weight: 700;
                color: #292638;
            ">ShopAssist</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        "<h1 style='font-size:48px;'>Shopping,<br>made "
        "<span style='color:#879477;'>simpler.</span></h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='font-size:18px;'>Your personal shopping "
        "support assistant.</p>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("🎧  Get instant help")
    st.markdown("⚡  Find answers quickly")
    st.markdown("💚  Shop with confidence")

    st.markdown("<br>", unsafe_allow_html=True)

    st.caption("SHOPASSIST • YOUR AI SHOPPING COMPANION")


# ---------------- RIGHT SECTION - CHATBOT ----------------

with right_col:

    with st.container(border=True):

        # Chatbot heading
        st.markdown("### 🛍️ ShopAssist AI")

        st.markdown(
            """
            <div style="
                display: flex;
                align-items: center;
                gap: 9px;
                color: #657653;
                font-size: 18px;
                font-weight: 500;
                margin-top: -5px;
            ">
                <span style="
                    height: 11px;
                    width: 11px;
                    background-color: #91B879;
                    border-radius: 50%;
                    display: inline-block;
                "></span>
                Online and ready to help
            </div>
            """,
            unsafe_allow_html=True
        )

        # Clear chat button
        if st.button("↻ Clear Chat", key="clear_chat"):
            st.session_state.messages = []
            st.rerun()

        st.markdown("---")

        # Initialize selected question
        selected_question = None

        # Welcome screen and topic suggestions
        if not st.session_state.messages:

            st.markdown("👋 Hello! Welcome to ShopAssist.")
            st.write("What can I help you with today?")

            st.markdown("#### Explore popular topics")

            topics = {
                "📦 Track Order": "Where is my order?",
                "💳 Payments": "What payment methods are accepted?",
                "🔄 Returns": "How do I request a product return?",
                "💰 Refunds": "I want my money back",
                "👤 Account": "How do I create an account?",
                "🎧 Support": "How can I contact customer support?"
            }

            topic_names = list(topics.keys())

            row1 = st.columns(3)
            row2 = st.columns(3)

            for i, topic in enumerate(topic_names):

                column = row1[i] if i < 3 else row2[i - 3]

                with column:

                    if st.button(topic, use_container_width=True):
                        selected_question = topics[topic]

        # ---------------- DISPLAY CHAT HISTORY ----------------

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):
                st.write(message["content"])

        # ---------------- CHAT INPUT ----------------

        user_question = st.chat_input("Ask your question here...")

        # Process either topic selection or typed question
        question_to_process = selected_question or user_question

        if question_to_process:

            st.session_state.messages.append({
                "role": "user",
                "content": question_to_process
            })

            answer, score = get_response(question_to_process)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            st.rerun()
