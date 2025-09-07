1. Game Setup

The game runs in fullscreen mode using Tkinter.

There’s a scoreboard (top-right) and a timer (top-left).

Players have 3 reveals (they can reveal the buggy code again if they forgot).

A random selection of 3 buggy code snippets are chosen each game.

2. Code Display

Each buggy program is shown in a Text widget.

Copy, paste, and right-click are disabled so players can’t cheat by copying the whole code.

3. Gameplay Flow

Player sees a buggy code snippet.

They have 10 seconds per question

If time runs out, the code area clears and only shows a placeholder:
"Type only the errored part here..."
→ So the player must only type the fix instead of the full program.

Player types their fix and presses "Check Fix & Run".

If the fix matches the correct one → +10 score and they move to the next bug.

If wrong → error popup and they can try again.

4. Reveals

Player has 3 reveals per challenge.

Reveal button re-displays the buggy program (in case they cleared it).

After reveals run out, the button is disabled.

5. Skip

Player can skip a bug and move to the next.

6. End of Game

When all selected snippets are completed, a messagebox shows:

🎉 “Game Over”

Total time taken

Then the program exits.
