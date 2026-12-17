// Pièces Unicode
const PIECES = {
    'P': '♙', 'N': '♘', 'B': '♗', 'R': '♖', 'Q': '♕', 'K': '♔',
    'p': '♟', 'n': '♞', 'b': '♝', 'r': '♜', 'q': '♛', 'k': '♚'
};

let selectedSquare = null;
let currentBoard = null;

// Nouvelle partie
async function newGame() {
    const level = document.getElementById('level').value;
    const response = await fetch('/api/new_game', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({level})
    });
    
    const data = await response.json();
    currentBoard = data.fen;
    renderBoard(data.fen);
    document.getElementById('status').textContent = "À vous de jouer !";
    document.getElementById('turn').textContent = "Blancs : À votre tour";
}

// Afficher l'échiquier
function renderBoard(fen) {
    const board = document.getElementById('chessboard');
    board.innerHTML = '';
    
    const position = fenToPosition(fen);
    
    for (let rank = 7; rank >= 0; rank--) {
        for (let file = 0; file < 8; file++) {
            const square = document.createElement('div');
            const isLight = (rank + file) % 2 === 0;
            square.className = `square ${isLight ? 'light' : 'dark'}`;
            square.dataset.square = String.fromCharCode(97 + file) + (rank + 1);
            
            const piece = position[rank * 8 + file];
            if (piece !== '.') {
                square.textContent = PIECES[piece];
            }
            
            square.addEventListener('click', () => onSquareClick(square));
            board.appendChild(square);
        }
    }
}

// Clic sur une case
function onSquareClick(square) {
    if (selectedSquare === null) {
        // Sélection d'une pièce
        if (square.textContent) {
            selectedSquare = square;
            square.classList.add('selected');
        }
    } else {
        // Déplacement
        const from = selectedSquare.dataset.square;
        const to = square.dataset.square;
        makeMove(from + to);
        
        selectedSquare.classList.remove('selected');
        selectedSquare = null;
    }
}

// Jouer un coup
async function makeMove(move) {
    const response = await fetch('/api/move', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({move})
    });
    
    const data = await response.json();
    if (data.success) {
        currentBoard = data.fen;
        renderBoard(data.fen);
        document.getElementById('turn').textContent = "Blancs : À votre tour";
    }
}

// Convertir FEN en position
function fenToPosition(fen) {
    const rows = fen.split(' ')[0].split('/');
    let position = '';
    
    for (let row of rows) {
        for (let char of row) {
            if (isNaN(char)) {
                position += char;
            } else {
                position += '.'.repeat(parseInt(char));
            }
        }
    }
    
    return position;
}
