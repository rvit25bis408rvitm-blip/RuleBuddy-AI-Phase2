
# RuleBuddy AI - Knowledge Base

knowledge_base = {

    "Ludo": {
        "facts": [
            "Each player starts with four tokens.",
            "A player needs a six to bring a token onto the board.",
            "Tokens move forward according to the dice number.",
            "An opponent's token can be captured by landing on its square.",
            "A captured token returns to its starting area.",
            "A token must reach the final home square.",
            "An exact dice number is needed to reach the final home square.",
            "The first player to bring all four tokens home wins."
        ],
        "rules": [
            {
                "condition": "A player has brought all four tokens home",
                "conclusion": "That player wins the game"
            }
        ]
    },

    "Chess": {
        "facts": [
            "Chess is played between two players.",
            "One player controls white pieces and the other controls black pieces.",
            "Each player starts with sixteen pieces.",
            "The chessboard contains sixty-four squares.",
            "Each type of chess piece has its own movement pattern."
        ],
        "rules": [
            {
                "condition": "At the start, each of the two players has sixteen chess pieces.",
                "conclusion": "There are thirty-two chess pieces in total at the start."
            }
        ]
    },

    "Snakes and Ladders": {
        "facts": [
            "Snakes and Ladders is a board game played with a numbered board.",
            "Players use a dice to move their tokens.",
            "Ladders connect lower squares to higher squares.",
            "Snakes connect higher squares to lower squares.",
            "The objective is to reach the final square."
        ],
        "rules": [
            {
                "condition": "A player's token reaches the lower square of a ladder.",
                "conclusion": "The token can advance to the ladder's higher square."
            }
        ]
    },

    "Monopoly": {
        "facts": [
            "Monopoly is a property trading board game.",
            "Players move around the board using dice.",
            "Players can purchase available properties.",
            "Properties can generate rent when opponents land on them.",
            "The game includes money, properties and special board spaces."
        ],
        "rules": [
            {
                "condition": "An opponent lands on a property that can generate rent.",
                "conclusion": "Rent may be generated for that property."
            }
        ]
    },

    "Carrom": {
        "facts": [
            "Carrom is played on a square wooden board.",
            "Players use a striker to hit carrom coins.",
            "The board has four corner pockets.",
            "Carrom includes black and white coins and a red queen.",
            "Players aim to pocket their assigned coins."
        ],
        "rules": [
            {
                "condition": "Players use a striker to hit coins and aim to pocket their assigned coins.",
                "conclusion": "The striker is used in the players' attempt to pocket coins."
            }
        ]
    },

    "Checkers": {
        "facts": [
            "Checkers is played between two players.",
            "The game uses a board with dark and light squares.",
            "Each player controls a set of pieces.",
            "Pieces generally move diagonally on dark squares.",
            "Some pieces can become kings."
        ],
        "rules": [
            {
                "condition": "Some pieces can become kings.",
                "conclusion": "A piece's status can change during play."
            }
        ]
    },

    "Tic-Tac-Toe": {
        "facts": [
            "Tic-Tac-Toe is played by two players.",
            "The game uses a three-by-three grid.",
            "One player uses X and the other uses O.",
            "Players take turns marking empty squares.",
            "The objective is to form a line of three matching symbols."
        ],
        "rules": [
            {
                "condition": "A player forms a line of three matching symbols.",
                "conclusion": "The stated game objective has been met."
            }
        ]
    },

    "Scrabble": {
        "facts": [
            "Scrabble is a word board game.",
            "Players use letter tiles to form words.",
            "Each letter tile has a point value.",
            "Players place words on a square game board.",
            "The game uses word and letter bonus squares."
        ],
        "rules": [
            {
                "condition": "A player forms a word using letter tiles.",
                "conclusion": "The letters in that word come from tiles that each have a point value."
            }
        ]
    },

    "Connect Four": {
        "facts": [
            "Connect Four is played by two players.",
            "The game uses a vertical grid.",
            "Players use different coloured discs.",
            "Players drop discs into columns.",
            "The objective is to connect four discs in a line."
        ],
        "rules": [
            {
                "condition": "A player connects four discs in a line.",
                "conclusion": "The stated game objective has been met."
            }
        ]
    },

    "Othello": {
        "facts": [
            "Othello is played by two players.",
            "The game uses a board with sixty-four squares.",
            "Players use black and white discs.",
            "Discs can be flipped from one colour to another.",
            "The objective is to have the most discs of your colour."
        ],
        "rules": [
            {
                "condition": "A disc is flipped from one colour to another.",
                "conclusion": "The number of discs of each colour can change during play."
            }
        ]
    },

    "Battleship": {
        "facts": [
            "Battleship is a strategy game for two players.",
            "Each player has a grid for placing ships.",
            "Players hide their ship positions from opponents.",
            "Players announce coordinates to attack.",
            "The objective is to locate the opponent's ships."
        ],
        "rules": [
            {
                "condition": "A player announces coordinates to attack while the opponent's ship positions are hidden.",
                "conclusion": "The announced coordinates are used to search for the hidden ships."
            }
        ]
    },

    "Clue": {
        "facts": [
            "Clue is a mystery deduction board game.",
            "Players investigate a fictional crime.",
            "The game uses character, weapon and room cards.",
            "Players collect clues during the game.",
            "The objective is to identify the correct solution."
        ],
        "rules": [
            {
                "condition": "Players collect clues during the game to identify the correct solution.",
                "conclusion": "Gathering clues is part of Clue's process for solving its mystery."
            }
        ]
    },

    "Risk": {
        "facts": [
            "Risk is a strategy board game.",
            "Players aim to control territories on a world map.",
            "The game uses armies and dice.",
            "Players can attack neighbouring territories.",
            "Players work towards achieving the game's victory objective."
        ],
        "rules": [
            {
                "condition": "A player attacks a neighbouring territory while aiming to control territories.",
                "conclusion": "Attacking a neighbouring territory is one action available in pursuit of territorial control."
            }
        ]
    },

    "Backgammon": {
        "facts": [
            "Backgammon is played by two players.",
            "The game uses a board with twenty-four points.",
            "Each player controls fifteen checkers.",
            "Players use two dice to move their checkers.",
            "The objective is to move all checkers off the board."
        ],
        "rules": [
            {
                "condition": "Two players each control fifteen checkers.",
                "conclusion": "The two players control thirty checkers altogether."
            }
        ]
    },

    "Chinese Checkers": {
        "facts": [
            "Chinese Checkers can be played by two or more players.",
            "The game uses a star-shaped board.",
            "Players control coloured marbles.",
            "Players move marbles by making steps and jumps.",
            "The objective is to move all marbles into the opposite home area."
        ],
        "rules": [
            {
                "condition": "A player is trying to move all marbles into the opposite home area.",
                "conclusion": "The objective is not complete while any of that player's marbles remain outside the opposite home area."
            }
        ]
    }

}
