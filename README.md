Markdown
# Arrange the Positions (Guess the Positions)

***THE WEBPAGE VERSION IS MADE WITH THE HELP OF AI ASSISTANCE***

A number-deduction logic puzzle game where you deduce a hidden permutation of numbers (`1` to `N`) by swapping two elements at a time and analyzing how many positions match after each move.

- **Live Web Demo:** [Play in Browser](https://cherryy-rgh.github.io/Arrange_the_Positions-Game-/)
- **Source Repository:** [GitHub Repo](https://github.com/cherryy-rgh/Arrange_the_Positions-Game-)

## How the Game Works

1. Choose the number of positions `N` (`N > 2`).
2. A secret hidden arrangement of numbers from `1` to `N` is generated randomly.
3. You start with the ordered list `[1, 2, ..., N]`.
4. After every move, the game tells you **how many elements are in their exact right position** (without revealing which specific positions match).
5. Swap **two elements at a time** until all `N` elements match the secret arrangement in as few moves as possible.

### Example Round (`N = 4`)
- **Hidden Target:** `[3, 1, 4, 2]`
- **Starting List:** `[1, 2, 3, 4]` → `0` elements in the right place
- **Swap `1` and `3`:** `[3, 2, 1, 4]` → `1` element in the right place (`3` is now at index 0)
- Continue deducing positions from the count changes until all `4` match.

  ## Features

- **Web Version (`index.html`):**
  - Interactive click-to-swap number tiles with instant feedback.
  - Move history log showing previous swaps and match-count changes.
  - Adjustable board size (`N > 2`) and quick reset/new-game controls.

- **Python CLI Version:**
  - Original terminal-based implementation built using Python's `random` module and list indexing.
 
