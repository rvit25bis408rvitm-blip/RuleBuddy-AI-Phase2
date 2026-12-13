# RuleBuddy AI – Board Game Rules Assistant

## Introduction

RuleBuddy AI is a local Streamlit chatbot that answers selected questions about 15 board games. It uses a Python knowledge base, keyword and regular-expression intent recognition, and student-project inference functions. It can show the facts or rules used for an answer, keep conversation context during a Streamlit session, and display forward- and backward-chaining results.

The application is deterministic and rule based. It does not use a large language model to generate answers.

## Phase 2 objective

Phase 2 demonstrates a small knowledge-based chatbot. Its objectives are to:

- Represent board-game information as facts and condition/conclusion rules.
- Recognize supported kinds of questions and refuse out-of-domain questions.
- Implement unification, forward chaining, and backward chaining in Python.
- Use basic dialogue context for follow-up questions.
- Show the supporting facts or rules and inference status for an answer.
- Document three manual proof demonstrations.

## Technologies

- Python
- Streamlit for the local interface and session state
- Python regular expressions for intent and fact matching
- A Python dictionary in `knowledge_base.py` for the active knowledge base
- Pytest and Streamlit AppTest for automated app tests
- Markdown for project and proof documentation

`requirements.txt` lists Streamlit. Pytest is used by the tests but is not currently listed in `requirements.txt`; install it separately in the project environment to run the test suite.

## Project structure

```text
RuleBuddy-AI/
├── app.py
├── dialogue.py
├── explanation.py
├── inference_engine.py
├── intent_recognition.py
├── knowledge_base.py
├── test_queries.py
├── requirements.txt
├── README.md
├── data/
│   ├── facts.json             # Empty placeholder; not loaded by the app
│   └── rules.json             # Empty placeholder; not loaded by the app
├── proofs/
│   └── proof_demonstrations.md
├── screenshots/               # Empty
└── tests/
    └── test_game_switching.py
```

The active facts and rules are in `knowledge_base.py`. The source files are at the project root; there is no separate `phase2/` directory. The workspace also contains local `.vscode/`, `venv/`, `__pycache__/`, and `.pytest_cache/` directories. The virtual environment and caches are local setup/generated files, not application source. No screenshots or GitHub repository URL are present in this workspace.

## Knowledge base

`knowledge_base.py` defines **15 games, 78 facts, and 15 rules**—one rule for each game. Facts are exact strings. Rules have a condition and a conclusion; conditions can be a string or a list of strings.

The supported games are Ludo, Chess, Snakes and Ladders, Monopoly, Carrom, Checkers, Tic-Tac-Toe, Scrabble, Connect Four, Othello, Battleship, Clue, Risk, Backgammon, and Chinese Checkers.

`data/facts.json` and `data/rules.json` are zero-byte placeholders. The application does not load them; they do not contain the active knowledge base.

## Intent recognition and dialogue

`intent_recognition.py` classifies questions using lowercased words, regular expressions, game names, and board-game context. It can return `winning_condition`, `game_rules`, `movement`, `rent_question`, `total_pieces`, `board_information`, `game_pieces`, `game_information`, or `unknown`.

`dialogue.py` stores the selected game, previous question, previous intent, and conversation history in Streamlit session state. It can use an explicitly named game or a basic reference such as “it” or “what about” to resolve follow-ups from the current context. The Clear Conversation control clears this session memory. Context handling is keyword based and does not provide general language or pronoun understanding.

## Inference engine

The functions in `inference_engine.py` implement simple, exact-string reasoning. The source contains these implementations; authorship by a particular student cannot be determined from the files alone.

### `unify(pattern, fact)`

Compares two sequences of equal length element by element. An uppercase string in the pattern acts as a variable. The function returns a substitution dictionary for a match, or `None` for a mismatch. If a variable occurs more than once, each occurrence must match the same value. This function operates on flat sequences.

### `forward_chain(facts, rules, trace=None)`

Copies the starting fact list and repeatedly scans the rules until no new conclusions are added. A rule fires when all its exact condition strings are in the current facts. It supports a single string condition or a list of conditions. It returns the expanded facts and can record which rules fired in a trace. It does not use `unify()` to match variables in natural-language rules.

### `backward_chain(goal, facts, rules, active_goals=None, trace=None)`

Checks whether the goal is an exact fact or can be proved from a rule with the exact same conclusion. It recursively tries to prove every condition of a matching rule; all conditions must succeed. It checks other matching rules if one rule’s conditions fail, and tracks active goals to stop a branch from looping. It returns `True` or `False` and can record a trace. It does not use `unify()` to match variable patterns in the chatbot’s natural-language rules.

The app also uses keyword and exact-string matching to select answer facts and goals. `unify()` is not integrated into that natural-language matching process.

## Answers and explanations

`app.py` runs the Streamlit interface, selects matching facts or rules, manages the question flow, and displays the answer. Its Inference Results section shows forward- and backward-chaining information for games with rules. “Why this answer?” uses `explanation.py` to display the answer and the facts or rules passed to the explanation function; it is an evidence summary, not a generated proof tree.

For the specific Checkers status question, the app answers YES when the existing rule conclusion is proved. For the specific Ludo player-winning question, it reports NOT PROVED when the required condition is absent. **NOT PROVED means the knowledge base does not establish the claim; it does not mean the claim is false.**

## Proof demonstrations

[`proofs/proof_demonstrations.md`](proofs/proof_demonstrations.md) contains three manually prepared examples based on the current knowledge base:

- **Checkers — YES:** a stored fact supports a stored rule conclusion about a piece’s status changing.
- **Ludo — NOT PROVED:** the player-specific rule condition is absent from the initial facts. This does not prove that the player lost or did not win.
- **Connect Four — YES:** the stated objective is already an initial fact and matches the query.

The document includes forward- and backward-chaining steps, CNF clauses, negated queries, and manual resolution steps. The application does not generate these proof demonstrations, convert formulas to CNF, or run resolution automatically. The examples use ground statements; they do not demonstrate variable substitutions using `unify()`.

## Install and run on Windows

Open PowerShell in the project folder. Create and activate a virtual environment, then install the application dependency:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If activation is unavailable, use the environment’s Python executable directly:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the application from the project folder:

```powershell
.\venv\Scripts\python.exe -m streamlit run app.py
```

Streamlit prints a local address to open in a browser. The first dependency installation may need internet access or a local package cache. Once Python and Streamlit are installed, the application code runs locally without external AI services.

## Automated tests

`tests/test_game_switching.py` contains nine pytest tests using Streamlit AppTest. They exercise the app’s displayed answers and selected-game/follow-up behavior, including the Checkers proof, Ludo token-entry responses and player-specific NOT PROVED result, Chess piece and board questions, Monopoly rent, and an out-of-domain refusal.

Pytest is not currently listed in `requirements.txt`. Install it in the virtual environment when needed, then run the tests from the project folder:

```powershell
.\venv\Scripts\python.exe -m pip install pytest
.\venv\Scripts\python.exe -m pytest -q
```

The latest verified test run for this workspace reported:

```text
.........                                                                [100%]
9 passed in 6.15s
```

`test_queries.py` is a separate console script. It prints ten sample questions with detected intents and checks 23 intent-recognition examples. It is not part of pytest and does not verify the app’s displayed answer for every sample.

## Limitations and known gaps

- Intent and fact selection use keywords, regular expressions, and exact strings rather than general natural-language understanding.
- Follow-up context is basic and limited to the current Streamlit session.
- The knowledge base has one rule per game and may not cover a complete game’s rules or every question.
- Chaining uses exact string conditions and conclusions. `unify()` is a separate utility, not integrated into chatbot rule matching.
- The proof trees, CNF conversion, and resolution steps are documented manually and are not generated by the app.
- `data/facts.json`, `data/rules.json`, and `screenshots/` are empty; there is no standalone `phase2/` folder in this workspace.
- No Phase 1 source or runnable application is available here, so a Phase 1 comparison has not been performed and no comparison results are claimed.
- This workspace does not provide a GitHub URL or evidence that the files have been uploaded.
- The repository files do not identify team members or USN numbers.

## Offline operation and external services

Code inspection found no OpenAI, Gemini, or other external API calls in the application. The chatbot uses local Python code, the local knowledge base, and Streamlit session state; it does not require an LLM service to answer questions. Installing Python packages for the first time may require internet access unless the packages are already available locally.

## AI assistance declaration

AI assistance was used for code review, debugging, test development, and preparation of project documentation and manual proof notes. The project files alone do not establish which team member authored each function. The team should describe individual contributions accurately and follow the college’s AI-use and citation requirements.
