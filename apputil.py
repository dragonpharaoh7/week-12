import numpy as np
from IPython.display import clear_output
import time
import seaborn as sns
import matplotlib.pyplot as plt


def update_board(current_board):
    """Run one step of Conway's Game of Life.

    Parameters
    ----------
    current_board : numpy.ndarray
        A binary array where 1 represents a "living" cell and 0 represents a
        "dead" cell. Edges wrap around.

    Returns
    -------
    numpy.ndarray
        The board after one step of the game.
    """
    neighbors = np.zeros_like(current_board)

    for row_shift in (-1, 0, 1):
        for col_shift in (-1, 0, 1):
            if row_shift == 0 and col_shift == 0:
                continue
            neighbors += np.roll(
                current_board, shift=(row_shift, col_shift), axis=(0, 1)
            )

    survives = (current_board == 1) & np.isin(neighbors, [2, 3])
    born = (current_board == 0) & (neighbors == 3)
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
