document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');
    const togglePassword = document.getElementById('togglePassword');
    const passwordInput = document.getElementById('password');
    const loginBtn = document.querySelector('.login-btn');
    const btnLoader = document.getElementById('btnLoader');
    const notification = document.getElementById('notification');

    // Cuentas de demostración
    const demoAccounts = {
        'admin': 'admin123',
        'cajero': 'cajero123',
        'cocina': 'cocina123'
    };

    // Alternar visibilidad de contraseña
    togglePassword.addEventListener('click', function() {
        const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
        passwordInput.setAttribute('type', type);
        this.innerHTML = type === 'password' ? '<i class="fas fa-eye"></i>' : '<i class="fas fa-eye-slash"></i>';
    });

    // Rellenar credenciales desde las tarjetas de demo
    document.querySelectorAll('.account-card').forEach(card => {
        card.addEventListener('click', function() {
            const user = this.getAttribute('data-user');
            const pass = this.getAttribute('data-pass');
            
            document.getElementById('username').value = user;
            document.getElementById('password').value = pass;
            
            showNotification(`Credenciales de ${user} cargadas`, 'success');
        });
    });

    // Manejar envío del formulario
    loginForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const username = document.getElementById('username').value.trim();
        const password = document.getElementById('password').value;
        
        if (!username || !password) {
            showNotification('Por favor, complete todos los campos', 'error');
            return;
        }
        
        // Simular proceso de login
        simulateLogin(username, password);
    });

    // Simular proceso de autenticación
    function simulateLogin(username, password) {
        setLoading(true);
        
        setTimeout(() => {
            if (demoAccounts[username] === password) {
                showNotification(`¡Bienvenido ${username}!`, 'success');
                // Aquí redirigirías al dashboard real
                setTimeout(() => {
                    setLoading(false);
                    // window.location.href = 'dashboard.html';
                }, 1500);
            } else {
                setLoading(false);
                showNotification('Usuario o contraseña incorrectos', 'error');
            }
        }, 2000);
    }

    // Mostrar/ocultar loading
    function setLoading(loading) {
        if (loading) {
            loginBtn.classList.add('loading');
            loginBtn.disabled = true;
        } else {
            loginBtn.classList.remove('loading');
            loginBtn.disabled = false;
        }
    }

    // Mostrar notificación
    function showNotification(message, type = 'error') {
        const notificationMessage = notification.querySelector('.notification-message');
        const notificationIcon = notification.querySelector('.notification-icon');
        
        notificationMessage.textContent = message;
        notification.className = `notification ${type} show`;
        
        setTimeout(() => {
            notification.classList.remove('show');
        }, 4000);
    }

    // Efectos de entrada
    const inputs = document.querySelectorAll('input');
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.parentElement.style.transform = 'scale(1.02)';
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.style.transform = 'scale(1)';
        });
    });

    // Cargar usuario recordado
    const rememberedUser = localStorage.getItem('rememberedUser');
    if (rememberedUser && document.getElementById('remember').checked) {
        document.getElementById('username').value = rememberedUser;
    }
});