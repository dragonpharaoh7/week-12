import time

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from IPython.display import clear_output


def update_board(current_board):
    """Run one step of Conway's Game of Life.

    Parameters
    ----------
    current_board : numpy.ndarray
        A binary array where 1 represents a "living" cell and 0 represents a
        "dead" cell. Cells outside the board are treated as dead.

    Returns
    -------
    numpy.ndarray
        The board after one step of the game.
    """
    padded = np.pad(current_board, pad_width=1, mode='constant', constant_values=0)
    neighbors = np.zeros_like(current_board, dtype=int)
    n_rows, n_cols = current_board.shape

    for row_shift in (-1, 0, 1):
        for col_shift in (-1, 0, 1):
            if row_shift == 0 and col_shift == 0:
                continue
            neighbors += padded[
                1 + row_shift : 1 + row_shift + n_rows,
                1 + col_shift : 1 + col_shift + n_cols,
            ]

    alive = current_board == 1
    dead = ~alive

    # Rule 1: a live cell with fewer than 2 neighbors dies (underpopulation).
    dies_lonely = alive & (neighbors < 2)
    # Rule 2: a live cell with more than 3 neighbors dies (overcrowding).
    dies_crowded = alive & (neighbors > 3)
    # Rule 3: a live cell with 2 or 3 neighbors survives.
    survives = alive & ~(dies_lonely | dies_crowded)
    # Rule 4: a dead cell with exactly 3 neighbors becomes alive (birth).
    born = dead & (neighbors == 3)

    updated_board = (survives | born).astype(current_board.dtype)

    return updated_board


def show_game(game_board, n_steps=10, pause=0.5):
    """
    Show `n_steps` of Conway's Game of Life, given the `update_board` function.

    Parameters
    ----------
    game_board : numpy.ndarray
        A binary array representing the initial starting conditions for
        Conway's Game of Life. In this array, 1 represents a "living"
        cell and 0 represents a "dead" cell.
    n_steps : int, optional
        Number of game steps to run through, by default 10
    pause : float, optional
        Number of seconds to wait between steps, by default 0.5
    """
    for step in range(n_steps):
        clear_output(wait=True)

        # update board
        game_board = update_board(game_board)

        # show board
        sns.heatmap(game_board, cmap='tab20c_r',
                    cbar=False, square=True, linewidths=1)
        plt.title(f'Board State at Step {step + 1}')
        plt.show()

        # wait for the next step
        if step + 1 < n_steps:
            time.sleep(pause)
