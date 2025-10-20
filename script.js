const API_BASE_URL = 'https://kx9gpogxo3.execute-api.ap-south-1.amazonaws.com/dev';

// Form switching functions
function showLogin() {
    document.getElementById('loginForm').classList.add('active');
    document.getElementById('signupForm').classList.remove('active');
}

function showSignup() {
    document.getElementById('signupForm').classList.add('active');
    document.getElementById('loginForm').classList.remove('active');
}

// Message display function
function showMessage(message, type) {
    const messageDiv = document.getElementById('message');
    messageDiv.textContent = message;
    messageDiv.className = `message ${type}`;
    messageDiv.classList.add('show');
    
    setTimeout(() => {
        messageDiv.classList.remove('show');
    }, 5000);
}

// Login form handler
document.getElementById('loginFormElement').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;
    const collegeName = document.getElementById('loginCollege').value;
    
    if (!email || !password) {
        showMessage('Please fill in all fields', 'error');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                college_email: email,
                password: password,
                college_name: collegeName
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showMessage('Login successful! Welcome to SkillRoute', 'success');
            // Clear form
            document.getElementById('loginFormElement').reset();
        } else {
            showMessage(data || 'Login failed', 'error');
        }
    } catch (error) {
        console.error('Login error:', error);
        showMessage('Network error. Please try again.', 'error');
    }
});

// Signup form handler
document.getElementById('signupFormElement').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const fullName = document.getElementById('signupName').value;
    const email = document.getElementById('signupEmail').value;
    const password = document.getElementById('signupPassword').value;
    const collegeName = document.getElementById('signupCollege').value;
    
    if (!fullName || !email || !password) {
        showMessage('Please fill in all fields', 'error');
        return;
    }
    
    // Validate email format
    if (!email.endsWith('@mits.ac.in') || email.length !== 21) {
        showMessage('Please enter a valid MITS college email', 'error');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/signup`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                full_name: fullName,
                college_email: email,
                password: password,
                college_name: collegeName
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showMessage('Registration successful! You can now login', 'success');
            // Clear form and switch to login
            document.getElementById('signupFormElement').reset();
            setTimeout(() => {
                showLogin();
            }, 2000);
        } else {
            showMessage(data || 'Registration failed', 'error');
        }
    } catch (error) {
        console.error('Signup error:', error);
        showMessage('Network error. Please try again.', 'error');
    }
});

// Email validation for signup
document.getElementById('signupEmail').addEventListener('blur', function() {
    const email = this.value;
    if (email && (!email.endsWith('@mits.ac.in') || email.length !== 21)) {
        showMessage('Email must be in format: xxxxxxxxxx@mits.ac.in', 'error');
    }
});

// Initialize - show login form by default
document.addEventListener('DOMContentLoaded', function() {
    showLogin();
});