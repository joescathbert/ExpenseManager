const toggleButton = document.getElementById('theme-toggle-button');
const root = document.documentElement;

function applyTheme() {
    const pageTheme = localStorage.getItem('page_theme');
    if (pageTheme === 'dark') {
        root.classList.add('dark');
        toggleButton.textContent = '☀️';
    } else {
        root.classList.remove('dark');
        toggleButton.textContent = '🌑';
    }
}

toggleButton.addEventListener('click', () => {
    const isDark = root.classList.toggle('dark');
    localStorage.setItem('page_theme', isDark ? 'dark' : 'light');
    applyTheme();
});

applyTheme();
