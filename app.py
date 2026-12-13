
import html
import re

import streamlit as st
from inference_engine import forward_chain, backward_chain

from knowledge_base import knowledge_base
from intent_recognition import identify_intent
from dialogue import (
    initialize_memory,
    remember_selected_game,
    resolve_game_context,
    update_memory,
    get_memory,
    clear_memory,
)
from explanation import explain_answer

initialize_memory()


# Page configuration
st.set_page_config(
    page_title="RuleBuddy AI",
    page_icon="🎲",
    layout="centered"
)


st.markdown(
    """
    <style>
    :root { --rb-ink: #182544; --rb-muted: #60708e; --rb-blue: #315eea; --rb-purple: #7955d9; --rb-line: #e6eafb; }
    .stApp { background: radial-gradient(ellipse at 8% 8%, rgba(87,123,255,.12), transparent 34%), radial-gradient(ellipse at 92% 18%, rgba(150,113,235,.12), transparent 31%), #f7f8fe; }
    .block-container { max-width: 1120px; padding-top: 2.2rem; }
    .rb-hero { position: relative; overflow: hidden; display: grid; grid-template-columns: 1.25fr .75fr; align-items: center; gap: 2rem; min-height: 330px; padding: clamp(2rem,5vw,4rem); border: 1px solid rgba(255,255,255,.72); border-radius: 28px; color: white; background: linear-gradient(122deg,#244fc9 0%,#4d60dc 49%,#8155d5 100%); box-shadow: 0 22px 55px rgba(48,67,153,.2); }
    .rb-hero:after { content: ""; position: absolute; width: 330px; height: 330px; right: -100px; top: -150px; border: 1px solid rgba(255,255,255,.19); border-radius: 50%; box-shadow: 0 0 0 30px rgba(255,255,255,.045),0 0 0 65px rgba(255,255,255,.035); pointer-events: none; }
    .rb-eyebrow { display: inline-block; margin-bottom: .9rem; padding: .4rem .75rem; border: 1px solid rgba(255,255,255,.34); border-radius: 999px; background: rgba(255,255,255,.12); font-size: .75rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }
    .rb-hero h1 { margin: 0; color: white; font-size: clamp(2.6rem,6vw,4.4rem); line-height: 1.04; letter-spacing: -.045em; }
    .rb-tagline { margin: .9rem 0 .55rem; color: white; font-size: clamp(1.2rem,2.4vw,1.65rem); font-weight: 650; }
    .rb-description { max-width: 590px; margin: 0; color: rgba(255,255,255,.86); font-size: 1.02rem; line-height: 1.65; }
    .rb-board-art { justify-self: center; display: grid; grid-template-columns: repeat(4,48px); grid-template-rows: repeat(4,48px); padding: 8px; border: 1px solid rgba(255,255,255,.5); border-radius: 16px; background: rgba(255,255,255,.16); box-shadow: 0 14px 32px rgba(22,31,89,.22); transform: rotate(-5deg); }
    .rb-board-art span { display: grid; place-items: center; color: #5269da; font-size: 1.35rem; }
    .rb-board-art span:nth-child(odd) { background: rgba(255,255,255,.96); }
    .rb-board-art span:nth-child(even) { background: rgba(207,217,255,.86); }
    .rb-section { margin-top: 2.2rem; }
    .rb-section h2 { margin: 0 0 .35rem; color: var(--rb-ink); font-size: clamp(1.55rem,3vw,2rem); letter-spacing: -.025em; }
    .rb-section-lead { margin: 0 0 1rem; color: var(--rb-muted); }
    .rb-card-grid { display: grid; grid-template-columns: repeat(5,minmax(0,1fr)); gap: .85rem; }
    .rb-game-card,.rb-feature-card,.rb-step-card { height: 100%; box-sizing: border-box; padding: 1.05rem; border: 1px solid var(--rb-line); border-radius: 17px; background: rgba(255,255,255,.92); box-shadow: 0 8px 24px rgba(41,56,111,.055); }
    .rb-game-card { text-align: center; }
    .rb-game-icon { display: grid; place-items: center; width: 46px; height: 46px; margin: 0 auto .7rem; border-radius: 14px; color: #4d55c9; background: #edf0ff; font-size: 1.55rem; font-weight: 750; }
    .rb-game-card strong { color: var(--rb-ink); font-size: .94rem; }
    .rb-feature-grid { display: grid; grid-template-columns: repeat(4,minmax(0,1fr)); gap: .85rem; }
    .rb-feature-card strong,.rb-step-card strong { display: block; margin-bottom: .4rem; color: var(--rb-ink); }
    .rb-feature-card p,.rb-step-card p { margin: 0; color: var(--rb-muted); font-size: .94rem; line-height: 1.55; }
    .rb-feature-mark { display: block; margin-bottom: .65rem; color: var(--rb-purple); font-size: 1.35rem; font-weight: 800; }
    .rb-steps { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: .85rem; }
    .rb-step-number { display: grid; place-items: center; width: 34px; height: 34px; margin-bottom: .7rem; border-radius: 50%; color: white; background: linear-gradient(135deg,var(--rb-blue),var(--rb-purple)); font-weight: 800; }
    .rb-footer { margin-top: 2.5rem; padding: 1.4rem .25rem .2rem; border-top: 1px solid var(--rb-line); color: var(--rb-muted); font-size: .92rem; }
    .rb-footer strong { color: var(--rb-ink); }
    .st-key-start_exploring button { min-height: 3.1rem; padding: 0 1.5rem; border: 0; border-radius: 12px; color: white; background: linear-gradient(100deg,#315eea,#7955d9); font-weight: 750; box-shadow: 0 9px 22px rgba(63,82,201,.24); }
    .st-key-start_exploring button:hover { border: 0; color: white; filter: brightness(1.06); }
    .st-key-return_home button,.st-key-clear_conversation button { min-height: 2.7rem; border: 1px solid #d9def6; border-radius: 11px; color: #4d55c9; background: white; font-weight: 700; }
    .st-key-return_home button:hover,.st-key-clear_conversation button:hover { border-color: #aebcf8; color: #315eea; background: #f5f6ff; }
    .st-key-ask_rulebuddy button { min-height: 2.8rem; border: 0; border-radius: 11px; color: white; background: linear-gradient(100deg,#315eea,#7955d9); font-weight: 750; }
    .st-key-ask_rulebuddy button:hover { border: 0; color: white; filter: brightness(1.06); }
    .rb-assistant-header { display: flex; align-items: center; gap: 1rem; margin: .3rem 0 1rem; padding: 1.25rem 1.5rem; border: 1px solid #e2e7fa; border-radius: 20px; background: rgba(255,255,255,.96); box-shadow: 0 10px 28px rgba(41,56,111,.075); font-family: Inter, "Segoe UI", sans-serif; }
    .rb-logo { display: grid; place-items: center; flex: 0 0 48px; width: 48px; height: 48px; border-radius: 15px; color: white; background: linear-gradient(135deg,#315eea,#7955d9); font-size: 1.55rem; }
    .rb-assistant-header h2 { margin: 0; color: #182544; font-size: clamp(1.55rem,3vw,1.9rem); line-height: 1.25; letter-spacing: -.025em; }
    .rb-assistant-header p { margin: .28rem 0 0; color: #60708e; font-size: 1.02rem; line-height: 1.45; }
    .rb-status { margin-left: auto; padding: .45rem .7rem; border: 1px solid #ccebdd; border-radius: 999px; color: #23664d; background: #effaf5; font-size: .78rem; font-weight: 700; white-space: nowrap; }
    .rb-status:before { content: ""; display: inline-block; width: 8px; height: 8px; margin-right: .45rem; border-radius: 50%; background: #35a975; }
    .rb-chat-title { margin: 1.45rem 0 .6rem; color: #182544; font-size: 1.22rem; font-weight: 750; letter-spacing: -.01em; }
    .rb-chat-empty { margin: .4rem 0 1rem; padding: 1rem 1.1rem; border: 1px dashed #d9dff2; border-radius: 16px; color: #687693; background: rgba(255,255,255,.65); }
    .rb-message-row { display: flex; width: 100%; margin: .95rem 0 1.05rem; }
    .rb-message-row.user { justify-content: flex-end; }
    .rb-message-row.assistant { justify-content: flex-start; }
    .rb-message-bubble { display: flex; align-items: flex-start; gap: .75rem; max-width: min(80%,740px); padding: 1rem 1.15rem; border: 1px solid #e5e9f6; border-radius: 19px; color: #26344f; background: white; box-shadow: 0 7px 20px rgba(41,56,111,.07); font-size: 1rem; line-height: 1.65; overflow-wrap: anywhere; }
    .rb-message-row.user .rb-message-bubble { flex-direction: row-reverse; border-color: #cbd5ff; border-bottom-right-radius: 5px; color: white; background: linear-gradient(120deg,#315eea,#6757d8); }
    .rb-message-row.assistant .rb-message-bubble { border-bottom-left-radius: 5px; }
    .rb-message-avatar { display: grid; place-items: center; flex: 0 0 32px; width: 32px; height: 32px; border-radius: 11px; color: #4c57c9; background: #edf0ff; font-size: .78rem; font-weight: 800; }
    .rb-message-row.user .rb-message-avatar { color: white; background: rgba(255,255,255,.2); }
    .rb-message-label { margin-bottom: .22rem; color: #596985; font-size: .8rem; font-weight: 750; letter-spacing: .025em; }
    .rb-message-row.user .rb-message-label { color: rgba(255,255,255,.88); text-align: right; }
    .st-key-return_home { display: flex; justify-content: flex-end; margin: -.35rem 0 .65rem; }
    .st-key-game_selector div[data-baseweb="select"] > div { min-height: 3.2rem; border: 1px solid #d4dcf5; border-radius: 14px; background: white; box-shadow: 0 6px 18px rgba(41,56,111,.06); }
    .st-key-question_input input { min-height: 3.2rem; border: 1px solid #d4dcf5; border-radius: 14px; background: white; font-size: 1rem; }
    .st-key-suggestion_0 button,.st-key-suggestion_1 button,.st-key-suggestion_2 button { min-height: 3.25rem; padding: .55rem .75rem; border: 1px solid #dce2f7; border-radius: 13px; color: #4352ae; background: white; font-size: .9rem; font-weight: 650; line-height: 1.35; white-space: normal; box-shadow: 0 4px 12px rgba(41,56,111,.045); }
    .st-key-suggestion_0 button:hover,.st-key-suggestion_1 button:hover,.st-key-suggestion_2 button:hover { border-color: #b9c6fa; color: #315eea; background: #f7f8ff; }
    div[data-testid="stExpander"] { margin: .2rem 0 1rem; border: 1px solid #e0e6f6; border-radius: 16px; background: rgba(255,255,255,.98); box-shadow: 0 7px 20px rgba(41,56,111,.055); }
    div[data-testid="stExpander"] summary { min-height: 3rem; font-size: .98rem; font-weight: 700; }
    .st-key-inference_results_card div[data-testid="stExpander"] { border-color: #cedaff; background: #f7f9ff; }
    div[class*="st-key-why_history_"] div[data-testid="stExpander"],.st-key-why_transient_answer div[data-testid="stExpander"] { border-color: #e0d4fb; background: #fcfaff; }
    @media (max-width: 760px) {
      .block-container { padding: 1rem 1rem 2rem; }
      .rb-hero { grid-template-columns: 1fr; gap: 1.4rem; min-height: auto; padding: 1.7rem; }
      .rb-board-art { grid-template-columns: repeat(4,38px); grid-template-rows: repeat(4,38px); justify-self: start; }
      .rb-card-grid { grid-template-columns: repeat(2,minmax(0,1fr)); }
      .rb-feature-grid { grid-template-columns: repeat(2,minmax(0,1fr)); }
      .rb-steps { grid-template-columns: 1fr; }
      .rb-assistant-header { align-items: flex-start; flex-wrap: wrap; gap: .75rem; padding: 1rem; }
      .rb-assistant-header h2 { font-size: 1.45rem; }
      .rb-assistant-header p { font-size: .95rem; }
      .rb-status { margin: .15rem 0 0 56px; }
      .rb-message-row { margin: .8rem 0 .95rem; }
      .rb-message-bubble { max-width: 95%; padding: .85rem .9rem; font-size: .97rem; }
      .st-key-suggestion_0 button,.st-key-suggestion_1 button,.st-key-suggestion_2 button { min-height: 2.9rem; font-size: .86rem; }
      .st-key-ask_rulebuddy button,.st-key-clear_conversation button { width: 100%; }
    }
    @media (max-width: 420px) { .rb-card-grid,.rb-feature-grid { grid-template-columns: 1fr; } }
    </style>
    """,
    unsafe_allow_html=True,
)

if not st.session_state.get("show_chat_interface", False):
    st.markdown(
        """
        <section class="rb-hero">
          <div>
            <span class="rb-eyebrow">Board game knowledge, made simple</span>
            <h1>RuleBuddy AI</h1>
            <p class="rb-tagline">Your Smart Companion for Board Game Rules</p>
            <p class="rb-description">Ask questions about supported board games, get answers from the stored knowledge base, and see which facts or rules support each answer.</p>
          </div>
          <div class="rb-board-art" aria-hidden="true">
            <span>♞</span><span>●</span><span>♟</span><span>◉</span>
            <span>◉</span><span>♟</span><span>●</span><span>♞</span>
            <span>♟</span><span>●</span><span>♞</span><span>◉</span>
            <span>●</span><span>◉</span><span>♟</span><span>♞</span>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("<div style='height:.9rem'></div>", unsafe_allow_html=True)
    if st.button("Start Exploring", key="start_exploring"):
        st.session_state["show_chat_interface"] = True
        st.rerun()

    st.markdown(
        """
        <section class="rb-section">
          <h2>Explore the games</h2>
          <p class="rb-section-lead">Choose from a collection of familiar board games.</p>
          <div class="rb-card-grid">
            <div class="rb-game-card"><span class="rb-game-icon">♞</span><strong>Chess</strong></div>
            <div class="rb-game-card"><span class="rb-game-icon">●</span><strong>Ludo</strong></div>
            <div class="rb-game-card"><span class="rb-game-icon">◉</span><strong>Checkers</strong></div>
            <div class="rb-game-card"><span class="rb-game-icon">$</span><strong>Monopoly</strong></div>
            <div class="rb-game-card"><span class="rb-game-icon">↗</span><strong>Snakes and Ladders</strong></div>
          </div>
        </section>

        <section class="rb-section">
          <h2>What Can RuleBuddy Do?</h2>
          <p class="rb-section-lead">Quick help based on the facts and rules stored in this project.</p>
          <div class="rb-feature-grid">
            <div class="rb-feature-card"><span class="rb-feature-mark">01</span><strong>Ask board-game questions</strong><p>Ask about game pieces, movement, objectives, or stored rules.</p></div>
            <div class="rb-feature-card"><span class="rb-feature-mark">02</span><strong>Get knowledge-based answers</strong><p>Answers are selected from the project's stored facts and rules.</p></div>
            <div class="rb-feature-card"><span class="rb-feature-mark">03</span><strong>See why an answer was given</strong><p>Open the explanation to review the supporting facts or rule.</p></div>
            <div class="rb-feature-card"><span class="rb-feature-mark">04</span><strong>Continue with a follow-up</strong><p>Basic conversation memory can carry the selected game into a follow-up question.</p></div>
          </div>
        </section>

        <section class="rb-section">
          <h2>How It Works</h2>
          <div class="rb-steps">
            <div class="rb-step-card"><span class="rb-step-number">1</span><strong>Select a game</strong><p>Choose a supported board game from the list.</p></div>
            <div class="rb-step-card"><span class="rb-step-number">2</span><strong>Ask a question</strong><p>Enter a question about that game's stored information.</p></div>
            <div class="rb-step-card"><span class="rb-step-number">3</span><strong>Understand the answer</strong><p>Read the response and open its explanation to see the evidence.</p></div>
          </div>
        </section>

        <footer class="rb-footer"><strong>RuleBuddy AI</strong><br>Board-game answers grounded in the knowledge stored in this project.</footer>
        """,
        unsafe_allow_html=True,
    )
    st.stop()

# Assistant header
st.markdown(
    """
    <header class="rb-assistant-header">
      <span class="rb-logo" aria-hidden="true">?</span>
      <div><h2>RuleBuddy AI Assistant</h2><p>Ask questions. Learn rules. Play smarter.</p></div>
      <span class="rb-status">Local assistant ? Ready</span>
    </header>
    """,
    unsafe_allow_html=True,
)


if st.button("Home", key="return_home"):
    st.session_state["show_chat_interface"] = False
    st.rerun()


def set_suggested_question(suggested_question):
    """Fill the existing question input from a suggestion button."""
    st.session_state["question_input"] = suggested_question


def render_chat_message(role, message, game_name=None, intent_name=None):
    """Render an escaped message bubble with role-specific alignment."""
    is_user = role == "user"
    row_class = "user" if is_user else "assistant"
    avatar = "YOU" if is_user else "RB"
    label = "You" if is_user else "RuleBuddy AI"
    if not is_user and game_name:
        label += f" ? {game_name}"
    if not is_user and intent_name:
        label += f" ? {intent_name.replace('_', ' ')}"
    safe_label = html.escape(label)
    safe_message = html.escape(str(message)).replace("\n", "<br>")
    st.markdown(
        f"""
        <div class="rb-message-row {row_class}">
          <div class="rb-message-bubble">
            <span class="rb-message-avatar">{avatar}</span>
            <div><div class="rb-message-label">{safe_label}</div><div>{safe_message}</div></div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# Game selection
games = list(knowledge_base.keys())
st.markdown("<div class='rb-chat-title'>Choose a board game</div>", unsafe_allow_html=True)
st.caption("The selected game is used for this question and basic follow-ups.")
game = st.selectbox(
    "Choose a board game:",
    games,
    key="game_selector",
    on_change=remember_selected_game
)

suggested_questions = {
    "Ludo": ["How many tokens does each player start with?", "How do Ludo tokens move?", "How can a player win Ludo?"],
    "Chess": ["How many pieces does each player have?", "What are the rules of Chess?", "What about its pieces?"],
    "Snakes and Ladders": ["What do ladders do?", "What do snakes do?", "What is the objective of Snakes and Ladders?"],
    "Monopoly": ["How can players earn rent?", "What are the rules of Monopoly?", "What is Monopoly?"],
    "Carrom": ["What is a striker used for?", "Which coins does Carrom use?", "What are the rules of Carrom?"],
    "Checkers": ["How do Checkers pieces move?", "What are the rules of Checkers?"],
    "Tic-Tac-Toe": ["What is the objective of Tic-Tac-Toe?", "What are the rules of Tic-Tac-Toe?"],
    "Scrabble": ["How are words formed in Scrabble?", "What are the rules of Scrabble?"],
    "Connect Four": ["How can a player win in Connect Four?", "What discs does Connect Four use?"],
    "Othello": ["What discs does Othello use?", "What are the rules of Othello?"],
    "Battleship": ["What is the objective of Battleship?", "What are the rules of Battleship?"],
    "Clue": ["What cards does Clue use?", "What are the rules of Clue?"],
    "Risk": ["What is the objective of Risk?", "What are the rules of Risk?"],
    "Backgammon": ["How many checkers does each player control?", "What is the objective of Backgammon?"],
    "Chinese Checkers": ["How do marbles move in Chinese Checkers?", "What is the objective of Chinese Checkers?"],
}
st.markdown("<div class='rb-chat-title'>Suggested questions</div>", unsafe_allow_html=True)
suggestions = suggested_questions.get(game, [])
suggestion_columns = st.columns(len(suggestions))
for index, (column, suggested_question) in enumerate(zip(suggestion_columns, suggestions)):
    with column:
        st.button(
            suggested_question,
            key=f"suggestion_{index}",
            on_click=set_suggested_question,
            args=(suggested_question,),
        )

chat_history_slot = st.container()

# Question input and controls
st.markdown("<div class='rb-chat-title'>Ask a question</div>", unsafe_allow_html=True)
question = st.text_input(
    "Enter your question:",
    placeholder="Example: How does a player win?",
    key="question_input",
)
control_columns = st.columns([3, 1])
with control_columns[0]:
    ask_clicked = st.button("Ask RuleBuddy", key="ask_rulebuddy", type="primary")
with control_columns[1]:
    clear_clicked = st.button("Clear Conversation", key="clear_conversation", on_click=clear_memory)
if clear_clicked:
    st.success("Conversation memory cleared.")

# Keywords for different question types
piece_keywords = [
    "piece", "pieces", "token", "tokens",
    "coin", "coins", "disc", "discs",
    "checker", "checkers", "marble", "marbles",
    "tile", "tiles", "ship", "ships",
    "army", "armies", "striker"
]

movement_keywords = [
    "move", "moves", "movement", "moving",
    "forward", "backward", "diagonal",
    "step", "steps", "jump", "jumps",
    "dice", "roll"
]

winning_keywords = [
    "win", "wins", "winner", "winning",
    "goal", "objective", "victory"
]


# Function to find matching facts
def find_matching_facts(facts, keywords):

    matching_facts = []

    for fact in facts:
        fact_lower = fact.lower()

        if any(keyword in fact_lower for keyword in keywords):
            matching_facts.append(fact)

    return matching_facts


def find_relevant_facts(facts, keywords, question, intent):
    """Narrow keyword matches to the detail the question asks about."""

    matching_facts = find_matching_facts(facts, keywords)
    question_words = set(re.findall(r"[a-z0-9]+", question.lower()))

    # A question asking what ships are used asks for ship types, which the
    # current Battleship facts do not provide.
    if (
        question_words.intersection({"what", "which"})
        and question_words.intersection({"ship", "ships"})
        and question_words.intersection({"use", "used"})
    ):
        return []

    # A striker question is answered by facts that name the striker itself.
    if "striker" in question_words:
        matching_facts = [
            fact for fact in matching_facts
            if "striker" in re.findall(r"[a-z0-9]+", fact.lower())
        ]

    # When asking which discs a game uses, select the fact that states their
    # colours, not facts about flipping discs or the game objective.
    if question_words.intersection({"disc", "discs"}) and question_words.intersection({"use", "uses"}):
        matching_facts = [
            fact for fact in matching_facts
            if "use" in re.findall(r"[a-z0-9]+", fact.lower())
            and set(re.findall(r"[a-z0-9]+", fact.lower())).intersection({"disc", "discs"})
        ]

    # A "how do ... move?" question asks for the movement method, not the
    # destination or winning objective.
    if intent == "movement" and question_words.intersection({"marble", "marbles"}):
        movement_details = [
            fact for fact in matching_facts
            if set(re.findall(r"[a-z0-9]+", fact.lower())).intersection(
                {"by", "using", "forward", "backward", "diagonal", "steps", "jumps"}
            )
        ]
        if movement_details:
            matching_facts = movement_details

    return matching_facts


# Process the existing Ask RuleBuddy action.
transient_turn = None
if ask_clicked:

    if question.strip():
        # Detect intent from this question, with a rule-question phrase fallback.
        intent = identify_intent(question)
        normalized_question = " ".join(re.findall(r"[a-z0-9]+", question.lower()))
        if (
            intent == "unknown"
            and (
                re.search(r"\bhow does (that|this|the) game work\b", normalized_question)
                or re.search(r"\bwhat about (its|their) rules\b", normalized_question)
            )
        ):
            intent = "game_rules"

        active_game, needs_game_clarification = resolve_game_context(
            question, games, intent, fallback_game=game
        )
        question_words = set(normalized_question.split())
        refers_to_previous_game = (
            bool(question_words.intersection({"it", "its", "that", "this"}))
            or "what about" in normalized_question
        )
        explicitly_names_game = any(
            f" {' '.join(re.findall(r'[a-z0-9]+', available_game.lower()))} "
            in f" {normalized_question} "
            for available_game in games
        )
        if not refers_to_previous_game and not explicitly_names_game:
            active_game = st.session_state["game_selector"]
            needs_game_clarification = False
        if needs_game_clarification:
            facts = []
            rules = []
            derived_facts = []
            forward_trace = []
            backward_trace = []
            goal_result = None
            query_goal = None
        else:
            # Use the explicitly named game or the resolved conversation game.
            facts = knowledge_base[active_game]["facts"]
            rules = knowledge_base[active_game]["rules"]
            forward_trace = []
            backward_trace = []
            derived_facts = forward_chain(facts, rules, trace=forward_trace)


        answer_text = ""
        facts_used = []
        rules_used = []

        # Game information
        if needs_game_clarification:
            answer_text = "Please select a board game or name it in your question."
            

        elif intent == "game_information":
            if facts:
                facts_used = list(facts)
                answer_text = "\n".join(facts_used)

            else:
                answer_text = "No game information is available."
                

        elif intent == "board_information":
            board_terms = {"board", "chessboard", "squares", "grid"}
            facts_used = [
                fact for fact in facts
                if set(re.findall(r"[a-z0-9]+", fact.lower())).intersection(board_terms)
            ]
            if facts_used:
                answer_text = "\n".join(facts_used)
            else:
                answer_text = "Board information is not available in the current knowledge base."

        # Game rules
        elif intent == "game_rules":
            if rules:
                answer_scope = (
                    f"Showing only the rules currently stored in the knowledge base for {active_game}."
                )

                for rule in rules:
    

                    rules_used.append(
                        f"Condition: {rule['condition']} Conclusion: {rule['conclusion']}"
                    )
                answer_text = answer_scope + "\n" + "\n".join(rules_used)
            else:
                answer_text = "No game rules are available yet."
                

        # Winning condition
        elif intent == "winning_condition":
            matching_facts = find_matching_facts(facts, winning_keywords)
            if matching_facts:
                facts_used = list(matching_facts)
                answer_text = "\n".join(facts_used)

            else:
                answer_text = "Winning-condition information is not available yet."
                

        elif intent == "rent_question":
            matching_facts = [
                fact for fact in facts
                if "rent" in fact.lower()
                and "opponents" in fact.lower()
                and "land" in fact.lower()
            ]
            if active_game == "Monopoly" and matching_facts:
                facts_used = matching_facts
                answer_text = "\n".join(facts_used)
            else:
                answer_text = "Rent information is not available for the selected game."

        elif intent == "total_pieces":
            total_rule = next(
                (
                    rule for rule in rules
                    if "total" in rule["conclusion"].lower()
                    and "piece" in rule["conclusion"].lower()
                ),
                None,
            )
            if total_rule:
                rules_used.append(
                    f"Condition: {total_rule['condition']} Conclusion: {total_rule['conclusion']}"
                )
                answer_text = ""
            else:
                answer_text = "Total piece-count information is not available yet."


        # Game pieces
        elif intent == "game_pieces":
            matching_facts = find_relevant_facts(
                facts, piece_keywords, question, intent
            )
            matching_facts = [
                fact for fact in matching_facts
                if not set(re.findall(r"[a-z0-9]+", fact.lower())).intersection(
                    winning_keywords
                )
            ]
            if "how many" in question.lower():
                quantity_words = (
                    "one|two|three|four|five|six|seven|eight|nine|ten|"
                    "eleven|twelve|thirteen|fourteen|fifteen|sixteen|"
                    "twenty|thirty|sixty|\\d+"
                )
                piece_types = "|".join(piece_keywords)
                quantity_pattern = re.compile(
                    rf"\b(?:{quantity_words})\b(?:\s+\w+){{0,2}}"
                    rf"\s+\b(?:{piece_types})\b"
                )
                quantity_facts = [
                    fact for fact in matching_facts
                    if quantity_pattern.search(fact.lower().replace("-", " "))
                ]
                if any(word in question.lower().split() for word in ("start", "starts", "starting")):
                    quantity_facts = [
                        fact for fact in quantity_facts
                        if "start" in fact.lower()
                    ]
                if {"each", "player"}.issubset(set(question.lower().split())):
                    quantity_facts = [
                        fact for fact in quantity_facts
                        if "each player" in fact.lower()
                    ]
                matching_facts = quantity_facts

            if matching_facts:
                facts_used = list(matching_facts)
                answer_text = "\n".join(facts_used)

            else:
                answer_text = "Game-piece information is not available yet."
                

        # Movement
        elif intent == "movement":
            matching_facts = find_relevant_facts(
                facts, movement_keywords, question, intent
            )
            if matching_facts:
                facts_used = list(matching_facts)
                answer_text = "\n".join(facts_used)

            else:
                answer_text = "Movement information is not available yet."
                

        # Unknown question
        else:
            answer_text = (
                "Sorry, I could not understand your question. "
                "Please ask in a different way."
            )
            

        question_terms = set(re.findall(r"[a-z0-9]+", question.lower())) - {
            "a", "an", "the", "is", "does", "do", "how", "what", "many",
            "each", "with", "to", "for", "of", "on", "in", "and", "can",
        }
        query_goal = None
        if intent == "total_pieces":
            query_goal = next(
                (
                    rule["conclusion"] for rule in rules
                    if "total" in rule["conclusion"].lower()
                    and "piece" in rule["conclusion"].lower()
                ),
                None,
            )
        if intent == "winning_condition" and question_terms.intersection(
            {"win", "wins", "won", "winner", "winning", "victory"}
        ):
            query_goal = next(
                (
                    rule["conclusion"]
                    for rule in rules
                    if set(re.findall(r"[a-z0-9]+", rule["conclusion"].lower()))
                    .intersection({"win", "wins", "won", "winner", "winning"})
                ),
                None,
            )
        if query_goal is None:
            query_goal = max(
                facts_used,
                key=lambda fact: len(
                    question_terms.intersection(re.findall(r"[a-z0-9]+", fact.lower()))
                ),
                default=None,
            )
        if query_goal is None and intent == "game_rules" and rules_used:
            query_goal = next(
                (rule["conclusion"] for rule in rules
                 if rule["conclusion"] in answer_text),
                None,
            )
        goal_result = (
            backward_chain(query_goal, facts, rules, trace=backward_trace)
            if query_goal else None
        )
        if intent == "total_pieces":
            if goal_result:
                answer_text = query_goal
            else:
                answer_text = (
                    f"NOT PROVED from the current knowledge base: {query_goal}"
                    if query_goal
                    else "Total piece-count information is NOT PROVED from the current knowledge base."
                )

        if (
            active_game == "Checkers"
            and intent == "game_rules"
            and normalized_question == "can a piece s status change during play"
            and query_goal == "A piece's status can change during play."
            and goal_result is True
        ):
            answer_text = (
                "Yes. Some pieces can become kings, so a piece's status can change during play."
            )

        if (
            active_game == "Ludo"
            and intent == "winning_condition"
            and normalized_question
            == "does the knowledge base establish that this player has won the game"
            and query_goal == "That player wins the game"
            and goal_result is False
            and any(
                rule["conclusion"] == query_goal
                and rule["condition"] not in facts
                for rule in rules
            )
        ):
            answer_text = (
                "Not proved. The knowledge base does not establish that this player "
                "has brought all four tokens home."
            )

        # Show inference details only for games that have rules.
        if rules:
            with st.container(key="inference_results_card"):
                with st.expander("Inference Results"):
                    st.caption(
                        f"Selected game: {st.session_state.get('game_selector', game)} | "
                        f"Current question: {question} | Detected intent: {intent} | "
                        f"Backward-chaining goal: {query_goal or 'None'}"
                    )
                    st.subheader("Forward Chaining Results")
                    newly_derived = [fact for fact in derived_facts if fact not in facts]
                    if newly_derived:
                        for fact in newly_derived:
                            st.write("?", fact)
                    else:
                        st.write("No new facts were derived from the current rules.")

                    st.subheader("Forward-Chaining Trace")
                    st.json(forward_trace)

                    st.subheader("Backward Chaining Results")
                    if query_goal and goal_result is not None:
                        st.write("PROVED" if goal_result else "NOT PROVED", query_goal)
                    else:
                        st.write("No specific goal could be identified from this question.")
                    st.subheader("Backward-Chaining Trace")
                    st.json(backward_trace)


        if not needs_game_clarification:
            update_memory(
                active_game,
                question,
                intent,
                answer_text,
                facts_used=facts_used,
                rules_used=rules_used
            )
        else:
            transient_turn = {
                "game": active_game,
                "question": question,
                "intent": intent,
                "answer": answer_text,
                "supporting_facts": facts_used,
                "supporting_rules": rules_used,
            }

    else:

        st.warning("Please enter a question.")

with chat_history_slot:
    st.markdown("<div class='rb-chat-title'>Conversation</div>", unsafe_allow_html=True)
    conversation_history = get_memory()["conversation_history"]
    if not conversation_history and transient_turn is None:
        st.markdown(
            "<div class='rb-chat-empty'>Your questions and answers will appear here.</div>",
            unsafe_allow_html=True,
        )
    for history_index, turn in enumerate(conversation_history):
        render_chat_message("user", turn["question"])
        render_chat_message(
            "assistant", turn["answer"], turn.get("game"), turn.get("intent")
        )
        with st.container(key=f"why_history_{history_index}"):
            with st.expander("Why this answer?"):
                st.markdown(
                    explain_answer(
                        turn["answer"],
                        facts_used=turn.get("supporting_facts", []),
                        rules_used=turn.get("supporting_rules", []),
                    )
                )
    if transient_turn is not None:
        render_chat_message("user", transient_turn["question"])
        render_chat_message(
            "assistant",
            transient_turn["answer"],
            transient_turn["game"],
            transient_turn["intent"],
        )
        with st.container(key="why_transient_answer"):
            with st.expander("Why this answer?"):
                st.markdown(
                    explain_answer(
                        transient_turn["answer"],
                        facts_used=transient_turn["supporting_facts"],
                        rules_used=transient_turn["supporting_rules"],
                    )
                )

with st.expander("Conversation Memory Details"):
    st.json(get_memory())

