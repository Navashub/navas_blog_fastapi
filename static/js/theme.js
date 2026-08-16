const themeBtn = document.getElementById('theme-btn');
const themeMenu = document.getElementById('theme-menu');
const themeLabel = document.getElementById('theme-label');

const labels = { light: 'Light', dark: 'Dark', auto: 'Auto' };

function applyTheme(choice) {
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    const isDark = choice === 'dark' || (choice === 'auto' && prefersDark);
    document.documentElement.classList.toggle('dark', isDark);
    themeLabel.textContent = labels[choice];
    localStorage.setItem('theme', choice);
}

themeBtn.addEventListener('click', () => themeMenu.classList.toggle('hidden'));

document.querySelectorAll('.theme-option').forEach(btn => {
    btn.addEventListener('click', () => {
        applyTheme(btn.dataset.theme);
        themeMenu.classList.add('hidden');
    });
});

document.addEventListener('click', (e) => {
    if (!themeBtn.contains(e.target) && !themeMenu.contains(e.target)) {
        themeMenu.classList.add('hidden');
    }
});

// set correct label on load
applyTheme(localStorage.getItem('theme') || 'auto');