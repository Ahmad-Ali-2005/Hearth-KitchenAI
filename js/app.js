// API Configuration
const API_BASE = 'http://localhost:8000/api';

// State management
let currentUser = null;
let conversationHistory = [];

// Initialize app
document.addEventListener('DOMContentLoaded', async () => {
    await checkAuthentication();
    setupEventListeners();
    if (currentUser) {
        // Show logout button
        const logoutBtn = document.getElementById('logoutBtn');
        if (logoutBtn) logoutBtn.style.display = 'inline-block';
        
        loadUserProfile();
        loadConversationHistory();
        loadKitchenInventory();
    }
});

// Authentication
async function checkAuthentication() {
    const token = localStorage.getItem('authToken');
    if (!token) {
        showLoginModal();
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/auth/verify/`, {
            headers: {
                'Authorization': `Token ${token}`,
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            currentUser = await response.json();
            console.log('User authenticated:', currentUser);
        } else {
            localStorage.removeItem('authToken');
            showLoginModal();
        }
    } catch (error) {
        console.error('Auth check failed:', error);
        showLoginModal();
    }
}

async function login(username, password) {
    try {
        console.log('Attempting login to:', `${API_BASE}/auth/login/`);
        const response = await fetch(`${API_BASE}/auth/login/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });

        console.log('Login response status:', response.status);
        
        if (response.ok) {
            const data = await response.json();
            console.log('Login successful:', data);
            localStorage.setItem('authToken', data.token);
            currentUser = data.user;
            hideLoginModal();
            loadUserProfile();
            loadConversationHistory();
            loadKitchenInventory();
        } else {
            const error = await response.json();
            console.error('Login error response:', error);
            alert('Login failed: ' + (error.detail || JSON.stringify(error) || 'Invalid credentials'));
        }
    } catch (error) {
        console.error('Login error:', error);
        alert('Login failed. Error: ' + error.message + '\n\nCheck if backend server is running on http://localhost:8000');
    }
}

async function register(username, email, password) {
    try {
        console.log('Attempting registration to:', `${API_BASE}/auth/register/`);
        const response = await fetch(`${API_BASE}/auth/register/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, email, password })
        });

        console.log('Registration response status:', response.status);

        if (response.ok) {
            const data = await response.json();
            console.log('Registration successful:', data);
            localStorage.setItem('authToken', data.token);
            currentUser = data.user;
            hideLoginModal();
            loadUserProfile();
            loadConversationHistory();
            loadKitchenInventory();
        } else {
            const error = await response.json();
            console.error('Registration error response:', error);
            alert('Registration failed: ' + JSON.stringify(error));
        }
    } catch (error) {
        console.error('Registration error:', error);
        alert('Registration failed. Error: ' + error.message + '\n\nCheck if backend server is running on http://localhost:8000');
    }
}

function logout() {
    localStorage.removeItem('authToken');
    currentUser = null;
    conversationHistory = [];
    window.location.reload();
}

// Helper to scroll to prompt
function scrollToPrompt() {
    document.getElementById('promptInput').focus();
    document.getElementById('promptInput').scrollIntoView({ behavior: 'smooth', block: 'center' });
}

// UI Event Listeners
function setupEventListeners() {
    // Prompt form submission
    const promptForm = document.getElementById('promptForm');
    if (promptForm) {
        promptForm.addEventListener('submit', handlePromptSubmit);
    }

    // Use Prompt buttons
    document.querySelectorAll('.food-card .btn.ghost').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const card = e.target.closest('.food-card');
            const promptText = card.querySelector('.prompt-suggestion').textContent;
            document.getElementById('promptInput').value = promptText;
            document.getElementById('promptInput').focus();
        });
    });

    // Quick prompt chips
    document.querySelectorAll('.chip').forEach(chip => {
        chip.addEventListener('click', (e) => {
            const text = e.target.textContent;
            document.getElementById('promptInput').value = text;
            document.getElementById('promptInput').focus();
        });
    });

    // Save buttons
    document.querySelectorAll('.food-card .btn:not(.ghost)').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const card = e.target.closest('.food-card');
            const title = card.querySelector('h4').textContent;
            saveRecipe(title);
        });
    });
}

// Prompt submission
async function handlePromptSubmit(e) {
    e.preventDefault();
    
    const promptInput = document.getElementById('promptInput');
    const prompt = promptInput.value.trim();
    
    if (!prompt) return;

    try {
        const token = localStorage.getItem('authToken');
        const response = await fetch(`${API_BASE}/recipes/generate/`, {
            method: 'POST',
            headers: {
                'Authorization': `Token ${token}`,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ prompt })
        });

        if (response.ok) {
            const recipe = await response.json();
            displayRecipe(recipe);
            addToConversationHistory(prompt, recipe);
            promptInput.value = '';
        } else {
            const error = await response.json();
            alert('Failed to generate recipe: ' + (error.detail || 'Unknown error'));
        }
    } catch (error) {
        console.error('Prompt submission error:', error);
        alert('Failed to generate recipe. Please try again.');
    }
}

// Load user profile
async function loadUserProfile() {
    try {
        const token = localStorage.getItem('authToken');
        const response = await fetch(`${API_BASE}/profile/`, {
            headers: {
                'Authorization': `Token ${token}`,
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            const profile = await response.json();
            updateProfileUI(profile);
        }
    } catch (error) {
        console.error('Failed to load profile:', error);
    }
}

function updateProfileUI(profile) {
    const profileSection = document.querySelector('.profile');
    if (!profileSection) return;

    // Update username
    const userNameEl = document.getElementById('userName');
    if (userNameEl) userNameEl.textContent = profile.username || currentUser.username || 'User';
    
    // Update meta information
    const userMetaEl = document.getElementById('userMeta');
    if (userMetaEl) {
        const parts = [];
        if (profile.cooking_level) parts.push(profile.cooking_level);
        if (profile.dietary_preference) parts.push(profile.dietary_preference);
        if (profile.cuisine_preference) parts.push(profile.cuisine_preference);
        userMetaEl.textContent = parts.length > 0 ? parts.join(' · ') : 'Home cook';
    }
    
    // Update stats
    const recipeCountEl = document.getElementById('recipeCount');
    const savedCountEl = document.getElementById('savedCount');
    const monthlyBudgetEl = document.getElementById('monthlyBudget');
    
    if (recipeCountEl) recipeCountEl.textContent = profile.recipe_count || 0;
    if (savedCountEl) savedCountEl.textContent = profile.saved_count || 0;
    if (monthlyBudgetEl) monthlyBudgetEl.textContent = `$${profile.monthly_budget || 150}`;
    
    // Update avatar if provided
    if (profile.avatar) {
        const avatarEl = document.getElementById('userAvatar');
        if (avatarEl) avatarEl.src = profile.avatar;
    }
}

// Load conversation history
async function loadConversationHistory() {
    try {
        const token = localStorage.getItem('authToken');
        const response = await fetch(`${API_BASE}/conversations/`, {
            headers: {
                'Authorization': `Token ${token}`,
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            conversationHistory = await response.json();
            updateConversationUI();
        }
    } catch (error) {
        console.error('Failed to load conversation history:', error);
    }
}

function updateConversationUI() {
    const historyList = document.getElementById('historyList');
    if (!historyList) return;

    if (conversationHistory.length === 0) {
        historyList.innerHTML = `
            <li>
                <div class="h-title">No conversations yet</div>
                <div class="h-sub">Start by generating a recipe!</div>
            </li>
        `;
        return;
    }

    historyList.innerHTML = conversationHistory.slice(0, 5).map(conv => `
        <li>
            <div class="h-title">${conv.title}</div>
            <div class="h-sub">${conv.description}</div>
        </li>
    `).join('');
}

function addToConversationHistory(prompt, recipe) {
    conversationHistory.unshift({
        title: recipe.title || prompt.slice(0, 30),
        description: prompt.slice(0, 50)
    });
    updateConversationUI();
}

// Kitchen inventory
async function loadKitchenInventory() {
    try {
        const token = localStorage.getItem('authToken');
        const response = await fetch(`${API_BASE}/kitchen/inventory/`, {
            headers: {
                'Authorization': `Token ${token}`,
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            const inventory = await response.json();
            updateInventoryUI(inventory);
        }
    } catch (error) {
        console.error('Failed to load inventory:', error);
    }
}

function updateInventoryUI(inventory) {
    const inventoryContainer = document.getElementById('kitchenInventory');
    if (!inventoryContainer) return;

    if (!inventory || inventory.length === 0) {
        inventoryContainer.innerHTML = `
            <div class="item">
                <div class="name">No items yet</div>
                <div class="meta">Add items through the admin panel</div>
            </div>
        `;
        return;
    }

    inventoryContainer.innerHTML = inventory.slice(0, 6).map(item => `
        <div class="item">
            <div class="name">${item.name}</div>
            <div class="meta">${item.status}</div>
        </div>
    `).join('');
}

// Display recipe
function displayRecipe(recipe) {
    // Create modal or update main area with recipe details
    const recipeModal = document.createElement('div');
    recipeModal.className = 'recipe-modal';
    recipeModal.innerHTML = `
        <div class="modal-overlay" onclick="this.parentElement.remove()"></div>
        <div class="modal-content card">
            <button class="modal-close" onclick="this.closest('.recipe-modal').remove()">✕</button>
            <h2>${recipe.title}</h2>
            <div class="recipe-meta">
                <span>⏱ ${recipe.cooking_time || '30'} mins</span>
                <span>💰 ${recipe.budget || 'Medium'}</span>
                <span>👤 Serves ${recipe.servings || '2-4'}</span>
            </div>
            <h3>Ingredients</h3>
            <ul>${(recipe.ingredients || []).map(i => `<li>${i}</li>`).join('')}</ul>
            <h3>Instructions</h3>
            <ol>${(recipe.instructions || []).map(i => `<li>${i}</li>`).join('')}</ol>
            <div class="modal-actions">
                <button class="btn" onclick="saveRecipe('${recipe.title}')">Save Recipe</button>
                <button class="btn ghost" onclick="this.closest('.recipe-modal').remove()">Close</button>
            </div>
        </div>
    `;
    document.body.appendChild(recipeModal);
}

// Save recipe
async function saveRecipe(title) {
    try {
        const token = localStorage.getItem('authToken');
        const response = await fetch(`${API_BASE}/recipes/save/`, {
            method: 'POST',
            headers: {
                'Authorization': `Token ${token}`,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ title })
        });

        if (response.ok) {
            alert('Recipe saved!');
        } else {
            alert('Failed to save recipe');
        }
    } catch (error) {
        console.error('Save recipe error:', error);
    }
}

// Login/Register Modal
function showLoginModal() {
    const modal = document.createElement('div');
    modal.id = 'authModal';
    modal.className = 'auth-modal';
    modal.innerHTML = `
        <div class="modal-overlay"></div>
        <div class="modal-content card">
            <h2>Welcome to Hearth</h2>
            <p class="auth-subtitle">Please login or create an account to continue</p>
            <div class="auth-tabs">
                <button class="tab-btn active" onclick="switchAuthTab('login')">Login</button>
                <button class="tab-btn" onclick="switchAuthTab('register')">Register</button>
            </div>
            <form id="loginForm" class="auth-form">
                <input type="text" name="username" placeholder="Username" required>
                <input type="password" name="password" placeholder="Password" required>
                <button type="submit" class="btn primary">Login</button>
            </form>
            <form id="registerForm" class="auth-form" style="display:none;">
                <input type="text" name="username" placeholder="Username" required>
                <input type="email" name="email" placeholder="Email" required>
                <input type="password" name="password" placeholder="Password" required>
                <button type="submit" class="btn primary">Register</button>
            </form>
        </div>
    `;
    document.body.appendChild(modal);

    document.getElementById('loginForm').addEventListener('submit', (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        login(formData.get('username'), formData.get('password'));
    });

    document.getElementById('registerForm').addEventListener('submit', (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        register(formData.get('username'), formData.get('email'), formData.get('password'));
    });
}

function hideLoginModal() {
    const modal = document.getElementById('authModal');
    if (modal) modal.remove();
}

window.switchAuthTab = function(tab) {
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
    
    if (tab === 'login') {
        document.getElementById('loginForm').style.display = 'block';
        document.getElementById('registerForm').style.display = 'none';
    } else {
        document.getElementById('loginForm').style.display = 'none';
        document.getElementById('registerForm').style.display = 'block';
    }
};
