import random
import streamlit as st

LABELS = {"s": "Snake (s)", "w": "Water (w)", "g": "Gun (g)"}


def game_win(user, computer):
    if user == computer:
        return None

    # Snake vs Water
    if user == "s" and computer == "w":
        return True
    if user == "w" and computer == "s":
        return False

    # Water vs Gun
    if user == "w" and computer == "g":
        return True
    if user == "g" and computer == "w":
        return False

    # Gun vs Snake
    if user == "g" and computer == "s":
        return True
    if user == "s" and computer == "g":
        return False

    return None


st.set_page_config(page_title="Snake, Water, Gun")
st.title("Snake, Water, Gun")
st.caption("Snake beats Water • Water beats Gun • Gun beats Snake")

if "wins" not in st.session_state:
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.draws = 0
if "last_round" not in st.session_state:
    st.session_state.last_round = None

col1, col2, col3 = st.columns(3)
col1.metric("Wins", st.session_state.wins)
col2.metric("Losses", st.session_state.losses)
col3.metric("Draws", st.session_state.draws)

user_choice = st.radio(
    "Your turn:",
    options=["s", "w", "g"],
    format_func=lambda k: LABELS[k],
    horizontal=True,
)

if st.button("Play Round", type="primary"):
    computer_choice = random.choice(["s", "w", "g"])
    result = game_win(user_choice, computer_choice)

    if result is None:
        st.session_state.draws += 1
        outcome = ("info", "It's a draw!")
    elif result:
        st.session_state.wins += 1
        outcome = ("success", "You win!")
    else:
        st.session_state.losses += 1
        outcome = ("error", "You lose!")

    st.session_state.last_round = (user_choice, computer_choice, outcome)
    st.rerun()

if st.session_state.last_round:
    u, c, (kind, msg) = st.session_state.last_round
    st.write(f"**You chose:** {LABELS[u]}")
    st.write(f"**Computer chose:** {LABELS[c]}")
    getattr(st, kind)(msg)

if st.button("Reset Score"):
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.draws = 0
    st.session_state.last_round = None
    st.rerun()