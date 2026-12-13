
# RuleBuddy AI - Test Queries

test_queries = [
    {
        "game": "Ludo",
        "question": "How many tokens does each player start with?"
    },
    {
        "game": "Ludo",
        "question": "How can a player win Ludo?"
    },
    {
        "game": "Chess",
        "question": "How many pieces does each player have?"
    },
    {
        "game": "Snakes and Ladders",
        "question": "What do ladders do?"
    },
    {
        "game": "Monopoly",
        "question": "How can players earn rent?"
    },
    {
        "game": "Carrom",
        "question": "What is a striker used for?"
    },
    {
        "game": "Checkers",
        "question": "How do checkers pieces move?"
    },
    {
        "game": "Tic-Tac-Toe",
        "question": "How many squares are on the grid?"
    },
    {
        "game": "Scrabble",
        "question": "How are words formed?"
    },
    {
        "game": "Connect Four",
        "question": "How can a player win?"
    }
]
from intent_recognition import identify_intent

print("\n===== RuleBuddy AI Test Results =====\n")

for test in test_queries:

    game = test["game"]
    question = test["question"]

    intent = identify_intent(question)

    print("Game:", game)
    print("Question:", question)
    print("Detected Intent:", intent)
    print("-----------------------------------")


# Intent-recognition checks: original Task 10 cases plus wording variations.
intent_test_cases = [
    {"question": "How can a player win Ludo?", "expected": "winning_condition"},
    {"question": "What is the objective in Ludo?", "expected": "winning_condition"},
    {"question": "How many tokens does each Ludo player start with?", "expected": "game_pieces"},
    {"question": "Which pieces are used in Chess?", "expected": "game_pieces"},
    {"question": "How do Ludo tokens move?", "expected": "movement"},
    {"question": "What movement do Checkers pieces make?", "expected": "movement"},
    {"question": "What is Monopoly?", "expected": "game_information"},
    {"question": "How many squares are on the Tic-Tac-Toe board?", "expected": "game_information"},
    {"question": "What are the rules of Monopoly?", "expected": "game_rules"},
    {"question": "How do you play Chess?", "expected": "game_rules"},
    {"question": "Can you tell me a joke?", "expected": "unknown"},
    {"question": "What is the capital of France?", "expected": "unknown"},
    {"question": "Will it rain tomorrow?", "expected": "unknown"},
    {"question": "How do I win a scholarship?", "expected": "unknown"},
    {"question": "Who wins Ludo?", "expected": "winning_condition"},
    {"question": "How can I achieve victory in Connect Four?", "expected": "winning_condition"},
    {"question": "What game pieces does Chess use?", "expected": "game_pieces"},
    {"question": "How do the pieces move in Chess?", "expected": "movement"},
    {"question": "Tell me about Ludo.", "expected": "game_information"},
    {"question": "What are the rules for playing Carrom?", "expected": "game_rules"},
    {"question": "What is the board in Chess like?", "expected": "game_information"},
    {"question": "Can I win a scholarship?", "expected": "unknown"},
    {"question": "Who won the last election?", "expected": "unknown"},
]

print("\n===== Intent Recognition Test Results =====\n")
passed = 0
for test in intent_test_cases:
    actual = identify_intent(test["question"])
    result = actual == test["expected"]
    passed += result
    print("Question:", test["question"])
    print("Expected:", test["expected"])
    print("Actual:", actual)
    print("Result:", "PASS" if result else "FAIL")
    print("-----------------------------------")

print(f"Total: {passed} passed, {len(intent_test_cases) - passed} failed")
