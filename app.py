import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import streamlit as st

from apputil import update_board

st.write(
    '''
# Week 12: Conway's Game of Life

Set the board size, choose a starting pattern, then step the simulation
forward one generation at a time.
''')

size = st.number_input(
    "Board size: ",
    min_value=3,
    max_value=50,
    value=10,
    step=1,
    format="%d",
)

start = st.radio("Starting conditions: ", ["Random", "Empty"])

if st.button("New board") or "board" not in st.session_state:
    if start == "Random":
        st.session_state.board = np.random.randint(2, size=(size, size))
    else:
        st.session_state.board = np.zeros((size, size), dtype=int)
    st.session_state.step = 0

if st.button("Next step"):
    st.session_state.board = update_board(st.session_state.board)
    st.session_state.step += 1

st.write(f"Step {st.session_state.step}, "
         f"{int(st.session_state.board.sum())} living cells.")

sns.set_theme(style="whitegrid")
fig, ax = plt.subplots()
sns.heatmap(st.session_state.board, cmap='tab20c_r', cbar=False,
            square=True, linewidths=1, ax=ax)
ax.set_title(f'Board State at Step {st.session_state.step}')
st.pyplot(fig)
