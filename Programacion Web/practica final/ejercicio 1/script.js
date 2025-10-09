const boton= document.getElementById("boton")
const parrafo= document.getElementById("parrafo")
let contador=0;
boton.addEventListener("click",mostrarmensaje)
parrafo.addEventListener("click",cambiarcolor)

function mostrarmensaje(){
    alert("Boton clickeado")
}

function cambiarcolor(){
    document.getElementById("texto").style.color="green";
}


function aumentar(){
    contador++;
    document.getElementById("contador").textContent=contador;
}

function disminuir(){
    contador--;
    document.getElementById("contador").textContent=contador;
}

function reset(){
    contador=0;
    document.getElementById("contador").textContent=contador;
}