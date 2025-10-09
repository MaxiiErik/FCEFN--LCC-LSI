const celdas = document.querySelectorAll('.celda');
const turnoTexto = document.getElementById('turno');
const resultadoTexto = document.getElementById('resultado');
const reiniciarBtn = document.getElementById('reiniciar');

let turnoActual = 'X';
let tablero = ['', '', '', '', '', '', '', '', ''];
let juegoActivo = true;

const combinacionesGanadoras = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8], // Horizontales
    [0, 3, 6], [1, 4, 7], [2, 5, 8], // Verticales
    [0, 4, 8], [2, 4, 6]             // Diagonales
];


celdas.forEach(celda => {
    celda.addEventListener('click', function() {
        const index = this.getAttribute('data-index');

        if (tablero[index] !== '' || !juegoActivo) return;

        tablero[index] = turnoActual;
        this.textContent = turnoActual;

        verificarGanador();
        cambiarTurno();
    });
});


function cambiarTurno() {
    turnoActual = turnoActual === 'X' ? 'O' : 'X'; 
    turnoTexto.textContent = `TURNO DE: ${turnoActual}`;
}

// Verificar si hay un ganador
function verificarGanador() {
    let rondaGanada = false;

    for (let i = 0; i < combinacionesGanadoras.length; i++) {
        const [a, b, c] = combinacionesGanadoras[i];
        if (tablero[a] && tablero[a] === tablero[b] && tablero[a] === tablero[c]) {
            rondaGanada = true;
            break;
        }
    }

    if (rondaGanada) {
        resultadoTexto.textContent = `GANADOR: ${turnoActual}!`;
        juegoActivo = false;
        return;
    }

    // Verificar empate
    if (!tablero.includes('')) {
        resultadoTexto.textContent = "EMPATE";
        juegoActivo = false;
    }
}

// Reiniciar el juego
reiniciarBtn.addEventListener('click', function() {
    turnoActual = 'X';
    tablero = ['', '', '', '', '', '', '', '', ''];
    juegoActivo = true;
    resultadoTexto.textContent = '';
    turnoTexto.textContent = `TURNO DE: ${turnoActual}`;
    celdas.forEach(celda => celda.textContent = '');
});