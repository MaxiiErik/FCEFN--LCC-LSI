let boton = document.getElementById("Calculo");

boton.addEventListener("click", () => {
    let aguatotal = parseFloat(document.getElementById("agua").value);
    let ducha = parseFloat(document.getElementById("baño").value) || 0;
    let cocina = parseFloat(document.getElementById("cocina").value) || 0;
    let limpieza = parseFloat(document.getElementById("limpieza").value) || 0;

    if (isNaN(aguatotal) || aguatotal <= 0) {
        alert("El campo Agua disponible por dia está vacío o es inválido.");
        return;
    }
    if (isNaN(ducha) || ducha < 0) {
        alert("El campo Actividad: Baño/Ducha está vacío o es inválido.");
        return;
    }
    if (isNaN(cocina) || cocina < 0) {
        alert("El campo Actividad: Cocina está vacío o es inválido.");
        return;
    }
    if (isNaN(limpieza) || limpieza < 0) {
        alert("El campo Actividad: Limpieza está vacío o es inválido.");
        return;
    }

    let totalusada = ducha + cocina + limpieza;
    let restante = aguatotal - totalusada;

    let p = document.getElementById('restante');
    p.innerHTML = "Agua restante: " + restante + " litros.";

    if (restante > aguatotal * 0.3) {
        p.style.backgroundColor = "blue";
    } else if (restante >= aguatotal * 0.1 && restante <= aguatotal * 0.3) {
        p.style.backgroundColor = "orange";
    } else if (restante < aguatotal * 0.1) {
        p.style.backgroundColor = "red";
    }
});
