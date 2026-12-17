from flask import Flask, render_template, jsonify, request, session
import chess
import random
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'chess-master-secret-key-2024'

# Stats utilisateur
user_stats = {
    'games_played': 0,
    'games_won': 0,
    'tactics_solved': 0,
    'openings_learned': 0,
    'rating': 1200
}

# Base de données d'ouvertures
OPENINGS = {
    "italian": {
        "name": "Italienne",
        "moves": ["e2e4", "e7e5", "g1f3", "b8c6", "f1c4"],
        "description": "Une des ouvertures les plus anciennes et solides.",
    },
    "spanish": {
        "name": "Espagnole (Ruy Lopez)",
        "moves": ["e2e4", "e7e5", "g1f3", "b8c6", "f1b5"],
        "description": "L'ouverture la plus jouée au niveau master.",
    },
    "sicilian": {
        "name": "Défense Sicilienne",
        "moves": ["e2e4", "c7c5"],
        "description": "La défense la plus populaire contre e4.",
    },
}

# Puzzles tactiques
TACTICS = [
    {
        "name": "Mat en 1",
        "fen": "5rk1/ppp2ppp/3p4/8/2PP4/1P2PqP1/P4PK1/R1BQ4 b - - 0 1",
        "solution": ["f3f2"],
        "theme": "mat",
    },
]

# Routes principales
@app.route('/')
def index():
    return render_template('index.html', stats=user_stats)

@app.route('/play')
def play():
    return render_template('play.html')

@app.route('/openings')
def openings():
    return render_template('openings.html', openings=OPENINGS)

@app.route('/tactics')
def tactics():
    return render_template('tactics.html', tactics=TACTICS)

# API - Nouvelle partie
@app.route('/api/new_game', methods=['POST'])
def new_game():
    board = chess.Board()
    session['board'] = board.fen()
    return jsonify({'fen': board.fen()})

# API - Jouer un coup
@app.route('/api/move', methods=['POST'])
def make_move():
    data = request.json
    move_uci = data.get('move')
    board = chess.Board(session.get('board'))
    
    try:
        move = chess.Move.from_uci(move_uci)
        if move in board.legal_moves:
            board.push(move)
            
            # Coup du bot (aléatoire pour l'instant)
            if not board.is_game_over():
                bot_moves = list(board.legal_moves)
                bot_move = random.choice(bot_moves)
                board.push(bot_move)
            
            session['board'] = board.fen()
            return jsonify({'success': True, 'fen': board.fen()})
    except:
        pass
    
    return jsonify({'success': False})

if __name__ == '__main__':
    app.run(debug=True, port=5000)


# Routes
@app.route('/')
def index():
    return render_template('index.html', stats=user_stats)

@app.route('/play')
def play():
    return render_template('play.html')

@app.route('/openings')
def openings():
    return render_template('openings.html', openings=OPENINGS)

@app.route('/tactics')
def tactics():
    return render_template('tactics.html', tactics=TACTICS)

# API - Nouvelle partie
@app.route('/api/new_game', methods=['POST'])
def new_game():
    board = chess.Board()
    session['board'] = board.fen()
    return jsonify({'fen': board.fen()})

# API - Jouer un coup
@app.route('/api/move', methods=['POST'])
def make_move():
    data = request.json
    move_uci = data.get('move')
    board = chess.Board(session.get('board'))
    
    try:
        move = chess.Move.from_uci(move_uci)
        if move in board.legal_moves:
            board.push(move)
            
            # Coup du bot
            if not board.is_game_over():
                bot_moves = list(board.legal_moves)
                bot_move = random.choice(bot_moves)
                board.push(bot_move)
            
            session['board'] = board.fen()
            return jsonify({'success': True, 'fen': board.fen()})
    except:
        pass
    
    return jsonify({'success': False})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
