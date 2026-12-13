# RuleBuddy AI - Dialogue Management

import streamlit as st
import re


def initialize_memory():
    """Create this Streamlit session's conversation memory if needed."""

    defaults = {
        "selected_game": None,
        "previous_question": None,
        "previous_intent": None,
        "conversation_history": [],
    }

    for key, default_value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default_value


def remember_selected_game():
    """Save a game explicitly selected in the app's game dropdown."""

    initialize_memory()
    selected_game = st.session_state.get("game_selector")
    if selected_game:
        st.session_state["selected_game"] = selected_game


def resolve_game_context(question, available_games, intent, fallback_game=None):
    """Resolve an explicit game name or a clear reference to prior context."""

    normalized_question = " ".join(re.findall(r"[a-z0-9]+", question.lower()))
    padded_question = f" {normalized_question} "

    for game in available_games:
        normalized_game = " ".join(re.findall(r"[a-z0-9]+", game.lower()))
        if f" {normalized_game} " in padded_question:
            return game, False

    words = set(normalized_question.split())
    refers_to_context = (
        bool(words.intersection({"it", "its", "that", "this"}))
        or "what about" in normalized_question
    )

    if refers_to_context:
        previous_game = st.session_state.get("selected_game")
        if previous_game:
            return previous_game, False
        return None, True

    # A normal, self-contained game question can use the current dropdown
    # selection even if the user has not changed the default option yet.
    return st.session_state.get("selected_game") or fallback_game, False


def update_memory(game, question, intent, answer, facts_used=None, rules_used=None):
    """Store the latest context and append a completed turn to the history."""

    initialize_memory()
    st.session_state["selected_game"] = game
    st.session_state["previous_question"] = question
    st.session_state["previous_intent"] = intent
    st.session_state["conversation_history"].append({
        "game": game,
        "question": question,
        "intent": intent,
        "answer": answer,
        "supporting_facts": list(facts_used or []),
        "supporting_rules": list(rules_used or []),
    })


def get_memory():
    """Return this session's conversation context and history."""

    initialize_memory()
    return {
        "selected_game": st.session_state["selected_game"],
        "previous_question": st.session_state["previous_question"],
        "previous_intent": st.session_state["previous_intent"],
        "conversation_history": st.session_state["conversation_history"],
    }


def clear_memory():
    """Clear all saved context and turns for this Streamlit session."""

    st.session_state["selected_game"] = None
    st.session_state["previous_question"] = None
    st.session_state["previous_intent"] = None
    st.session_state["conversation_history"] = []
