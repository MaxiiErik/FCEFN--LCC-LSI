document.getElementById('formRegistro').addEventListener('submit', function (e) {
    // Evita el envío del formulario si hay errores de validación
    e.preventDefault(); 
    
    // Obtener los valores de los campos
    const username = document.getElementById('username').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const confirmPassword = document.getElementById('confirmPassword').value;

    // Variables de error
    let valid = true;
    const errorUsername = document.getElementById('errorUsername');
    const errorEmail = document.getElementById('errorEmail');
    const errorPassword = document.getElementById('errorPassword');
    const errorConfirmPassword = document.getElementById('errorConfirmPassword');
    const resultado = document.getElementById('resultado');

    //Setear mensajes de error y resultado 
    errorUsername.textContent = '';
    errorEmail.textContent = '';
    errorPassword.textContent = '';
    errorConfirmPassword.textContent = '';
    resultado.textContent = ''; 

    // Nombres no permitidos
    const nombresProhibidos = ["Ana", "Pepe", "Pancho"];

    // Validación del nombre de usuario
    if (username.length < 3) {
        errorUsername.textContent = "Hacelo mas largo!... el nombre de usuario debe tener minimo 3 caracteres.";
        valid = false;
    } else if (nombresProhibidos.includes(username)) {
        errorUsername.textContent = "Este nombre no se puede usar. Ja!";
        valid = false;
    }

    // Validación del correo electrónico usando una expresión regular
    const regexEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!regexEmail.test(email)) {
        errorEmail.textContent = "No mi hermano, ingresá un correo electrónico válido.";
        valid = false;
    }

    // Validación de la contraseña (mínimo 8 caracteres)
    if (password.length < 8) {
        errorPassword.textContent = "Ojo! La contraseña debe tener al menos 8 caracteres.....";
        valid = false;
    }

    // Validación de la confirmación de contraseña
    if (confirmPassword !== password) {
        errorConfirmPassword.textContent = "A mi no me engañas... las contraseñas no coinciden.";
        valid = false;
    }

    // Si todas las validaciones son correctas
    if (valid) {
        const datosRegistro = {
            username: username,
            email: email,
            password: password
        };

        // Enviar los datos
        fetch('https://jsonplaceholder.typicode.com/posts', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(datosRegistro)
        })
        .then(response => response.json())
        .then(data => {
            console.log('Success:', data);
            resultado.textContent = "Registro exitoso.";
        })
        .catch(error => {
            console.error('Error:', error);
            resultado.textContent = "Ocurrió un error, reintente.";
        });
    }
});
