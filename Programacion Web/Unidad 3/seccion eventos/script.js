function saludar() {
    const saludoElemento = document.getElementById('saludo');
    saludoElemento.textContent = '¡Hola, bienvenido a la práctica N°3!';
}

// Función para cambiar  el color del header y foote
setTimeout(() => {
    const header = document.querySelector('header');
    const footer = document.querySelector('footer');
    header.style.backgroundColor = 'pink';
    footer.style.backgroundColor = 'lightblue';
}, 5000);

// Función para obtener datos de la API
// Función que saluda al usuario
function saludar() {
    const saludoElemento = document.getElementById('saludo');
    saludoElemento.textContent = '¡Hola, bienvenido a la práctica N°3!';
}

// Función para cambiar automáticamente el color del header y footer después de 5 segundos
setTimeout(() => {
    const header = document.querySelector('header');
    const footer = document.querySelector('footer');
    header.style.backgroundColor = 'pink';
    footer.style.backgroundColor = 'lightblue';
}, 5000);

// Función para obtener datos de la API y mostrarlos en una lista
document.getElementById('getDataBtn').addEventListener('click', () => {
    fetch('https://jsonplaceholder.typicode.com/posts')
        .then(response => response.json())
        .then(data => {
            const primerosDiez = data.slice(0, 10); // Obtener los primeros 10 elementos
            
            let lista = document.getElementById('listaDatos');
            if (!lista) {
                // Si no existe el elemento para la lista, crearlo
                lista = document.createElement('ul');
                lista.id = 'listaDatos';
                document.querySelector('main').appendChild(lista);
            }

            // Vaciar la lista
            lista.innerHTML = '';

            // Agregar los primeros 10 elementos como elementos de la lista
            primerosDiez.forEach(item => {
                const li = document.createElement('li');
                li.textContent = `${item.title}`;
                lista.appendChild(li);
            });
        })
})
