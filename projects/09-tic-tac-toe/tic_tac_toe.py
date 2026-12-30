"""CLI Tic-Tac-Toe game for two local players."""

from __future__ import annotations

WIN_LINES: tuple[tuple[int, int, int], ...] = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def create_board() -> list[str]:
    """Return an empty 3x3 board represented as 9 cells."""
    return [" "] * 9


def check_winner(board: list[str]) -> str | None:
    """Return 'X', 'O', 'draw', or None if the game is still active."""
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    if " " not in board:
        return "draw"
    return None


def make_move(board: list[str], position: int, player: str) -> None:
    """Place a player's mark at 1-indexed position (1-9)."""
    if not 1 <= position <= 9:
        raise ValueError("Position must be between 1 and 9.")
    idx = position - 1
    if board[idx] != " ":
        raise ValueError(f"Position {position} is already occupied.")
    board[idx] = player


def render_board(board: list[str]) -> str:
    """Render the board as a printable grid."""
    rows = []
    for r in range(3):
        cells = [board[r * 3 + c] if board[r * 3 + c] != " " else str(r * 3 + c + 1) for c in range(3)]
        rows.append(" " + " | ".join(cells) + " ")
    return "\n---+---+---\n".join(rows)


def play() -> None:
    board = create_board()
    current = "X"
    print("Tic-Tac-Toe (enter 1-9 to place your mark)")

    while True:
        print("\n" + render_board(board))
        raw = input(f"\nPlayer {current}, choose position (1-9): ").strip()
        try:
            make_move(board, int(raw), current)
        except ValueError as exc:
            print(f"Invalid move: {exc}")
            continue

        result = check_winner(board)
        if result == "draw":
            print("\n" + render_board(board) + "\nIt's a draw!")
            break
        if result in {"X", "O"}:
            print("\n" + render_board(board) + f"\nPlayer {result} wins!")
            break
        current = "O" if current == "X" else "X"


if __name__ == "__main__":
    play()
