function test(){
    var x= 20;
    let y= 90;
    const z=1;

    if (true){
        var x= 30; // Se re-declara afectando el valor fuera del bloque
        let y= 60; // Alcance limitado al bloque
        const z= 3; // Constante con alcance limitado al bloque
        //Imprimimos
        console.log("Dentro del bloque:");
        console.log("x (var): ",x);
        console.log("y (let): ",y);
        console.log("z (const): ",z);
    }
    console.log("Fuera del bloque:");
    console.log("x (var):", x);
    console.log("y (let):", y);
    console.log("z (const):", z);
}
test();

nombreDelGato("Dumas");

function nombreDelGato(nombre) {
  console.log("El nombre de mi gato es " + nombre);
}
//El resultado del código es: "El nombre de mi gato es Dumas"

var x = 1; // Inicializa x
console.log(x + " " + y); // '1 undefined'
var y = 2; // Inicializa y


function sumar(a, b) {
    return a + b;
}

const sumar = function(a, b) {
    return a + b;
};

const sumar = (a, b) => a + b;


function aplicarOperacion(a, b, operacion) {
    return operacion(a, b);
}


function sumar(a, b) {
    return a + b;
}


console.log(aplicarOperacion(5, 3, sumar));


const persona = {
    nombre: "Carlos",
    edad: 30,
    saludar: function() {
        console.log("Hola, soy " + this.nombre);
    }
};

persona.saludar();

function ejemplo() {
    let mensaje = "Hola desde la función";
    console.log(mensaje);
}

ejemplo();
console.log(mensaje); // Error: mensaje is not defined


function factorial(n) {
    if (n === 0) {
        return 1;
    } else {
        return n * factorial(n - 1);
    }
}

console.log(factorial(5));



const arreglo = [1, 2, 3, 4, 5, 6, 11, 23, 1, 989, 0, 1, 111, 645, 50, 45];

// a. Retornar el menor elemento del arreglo.
const menor = arreglo.reduce((min, actual) => (actual < min ? actual : min));
console.log("Menor elemento:", menor); // 0

// b. Retornar la suma de todos los elementos del arreglo.
const sumatoria = arreglo.reduce((acumulador, actual) => acumulador + actual, 0);
console.log("Suma total:", sumatoria); // 1897

// c. Retornar un arreglo donde cada elemento es el doble que en el arreglo original.
const doblararreglo = arreglo.map(num => num * 2);
console.log("Arreglo con elementos doblados:", doblararreglo);
// [2, 4, 6, 8, 10, 12, 22, 46, 2, 1978, 0, 2, 222, 1290, 100, 90]

// d. Retornar un arreglo con los elementos que sean mayores o iguales a 10.
const mayoresque10 = arreglo.filter(num => num >= 10);
console.log("Elementos mayores o iguales a 10:", mayoresque10);
// [11, 23, 989, 111, 645, 50, 45]

// e. Retornar el índice (en caso de existir) del primer elemento mayor a 10.
const indice = arreglo.findIndex(num => num > 10);
console.log("Índice del primer elemento mayor a 10:", indice); // 6


class Automovil {
    constructor(ruedas, puertas, color, velocidad = 0) {
        this.ruedas = ruedas;
        this.puertas = puertas;
        this.color = color;
        this.velocidad = velocidad;
    }

    // Método para aumentar la velocidad
    acelerar(incremento) {
        this.velocidad += incremento;
        console.log(`La nueva velocidad es ${this.velocidad} km/h`);
    }
}

// Instancia de la clase Automóvil
const miAuto = new Automovil(4, 4, 'rojo');

// Aumentar la velocidad del automóvil
miAuto.acelerar(20); // "La nueva velocidad es 20 km/h"
miAuto.acelerar(30); // "La nueva velocidad es 50 km/h"
