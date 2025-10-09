const boton= document.getElementById("calculo");
boton.addEventListener("click", calcular);

function calcular(){
    let num1= parseFloat(document.getElementById("num1").value);
    let num2= parseFloat(document.getElementById("num2").value);
    let operacion= document.getElementById("operacion").value;
    let resultado=0;
    if (isNaN(num1) || isNaN(num2)){
        alert("Introduce un número válido");
        return;
    }
    switch(operacion){
        case "sumar":
            resultado=num1+num2;
            break;
        case "restar":
            resultado=num1-num2;
            break;
        case "multiplicar":
            resultado=num1*num2;
            break;
        case "dividir":
            if(num2==0){
                alert("No se puede dividir por cero");
                return;
            }
            resultado=num1/num2;
            break;
    }
    document.getElementById("resultado").textContent=resultado;
}

function agregartarea(){
    let tareaTexto= document.getElementById("nuevaTarea").value;
    if(tareaTexto==""){
        alert("Introduce una tarea");
        return;
    }
    let li= document.createElement("li");
    li.textContent=tareaTexto;

    let eliminar= document.createElement("button");
    eliminar.textContent="Eliminar";
    eliminar.id="eliminar";
    eliminar.addEventListener("click", function(){
        li.remove();
    });

    li.appendChild(eliminar);
    document.getElementById("listaTareas").appendChild(li);
    document.getElementById("nuevaTarea").value="";
}

function iniciarTemporizador(){
    let segundos= parseInt(document.getElementById("segundos").value);
    let contador= document.getElementById("cuentaregresiva");
    if (isNaN(segundos) || segundos<=0){
        alert("Introduce un número válido");
        return;
    }
    let intervalo= setInterval(()=>{
        contador.textContent=segundos;
    if(segundos==0){
        clearInterval(intervalo);
        contador.textContent="Tiempo terminado";
    }
    segundos--;
    },1000);
}

function calcularIMC(){
    let peso= parseFloat(document.getElementById("peso").value);
    let altura= parseFloat(document.getElementById("altura").value);
    let resultado=0;
    if (isNaN(peso)){
        alert("Introduce un peso válido");
        return;
    }
    else if (isNaN(altura)){
        alert("Introduce una altura válida");
        return;
    }
    resultado= peso/(altura**2)*10000; //altura en cm
    document.getElementById("resultadoIMC").textContent=resultado.toFixed(2);
}