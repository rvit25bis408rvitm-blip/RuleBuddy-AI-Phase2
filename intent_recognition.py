# RuleBuddy AI - Intent Recognition

import re


GAME_NAMES = [
    "ludo",
    "chess",
    "snakes and ladders",
    "monopoly",
    "carrom",
    "checkers",
    "tic tac toe",
    "scrabble",
    "connect four",
    "othello",
    "battleship",
    "clue",
    "risk",
    "backgammon",
    "chinese checkers",
]


def identify_intent(question):
    """Classify a question using whole-word cues and board-game context."""

    question = question.lower().strip()
    words = set(re.findall(r"[a-z0-9]+", question))
    normalized_question = " ".join(re.findall(r"[a-z0-9]+", question))

    padded_question = f" {normalized_question} "
    mentions_game = any(
        f" {game_name} " in padded_question for game_name in GAME_NAMES
    )
    board_game_context = mentions_game or bool(words.intersection({
        "game", "board", "player", "players", "piece", "pieces", "token",
        "tokens", "coin", "coins", "disc", "discs", "checker", "checkers",
        "marble", "marbles", "tile", "tiles", "ship", "ships", "army",
        "armies", "striker", "ladder", "ladders", "snake", "snakes", "rent",
        "property", "properties", "queen", "cards", "grid", "squares", "word",
        "words", "form", "formed", "letter", "letters"
    }))

    # Require board-game context so general questions like "win a scholarship"
    # are not mistaken for questions about a game's winning condition.
    if board_game_context and words.intersection({
        "win", "wins", "won", "winner", "winning", "victory", "goal", "objective"
    }):
        return "winning_condition"

    # Check specific rule and movement cues before broad information or piece cues.
    if board_game_context and (
        words.intersection({"rule", "rules", "play", "playing"})
        or "how to play" in normalized_question
    ):
        return "game_rules"

    if board_game_context and words.intersection({
        "move", "moves", "movement", "moving", "forward", "backward",
        "diagonal", "step", "steps", "jump", "jumps", "roll", "dice"
    }):
        return "movement"

    if board_game_context and "rent" in words:
        return "rent_question"

    if board_game_context and words.intersection({"total", "altogether"}):
        return "total_pieces"

    if board_game_context and words.intersection({"board", "chessboard", "squares"}):
        return "board_information"

    if board_game_context and words.intersection({
        "piece", "pieces", "token", "tokens", "coin", "coins", "disc",
        "discs", "checker", "checkers", "marble", "marbles", "tile",
        "tiles", "ship", "ships", "army", "armies", "striker"
    }):
        return "game_pieces"

    if board_game_context and (
        {"what", "is"}.issubset(words)
        or {"what", "are"}.issubset(words)
        or {"what", "do"}.issubset(words)
        or "how many" in normalized_question
        or words.intersection({
            "about", "explain", "ladder", "ladders", "snake", "snakes",
            "rent", "property", "properties", "queen", "cards", "grid",
            "squares", "word", "words", "form", "formed", "letter", "letters"
        })
    ):
        return "game_information"

    return "unknown"
