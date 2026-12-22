/* Pure presentation controller for NetScout Liquid Glass theme & glass mode.
   Contains NO business logic, map logic, or data handling. */
(function () {
    const STORAGE_THEME = 'geofibra_theme';
    const STORAGE_GLASS = 'geofibra_glass_mode';
    const VALID_GLASS = new Set(['clear', 'default', 'tinted']);
    const VALID_THEME = new Set(['dark', 'light']);

    const root = document.documentElement;
    const rtQuery = typeof window.matchMedia === 'function'
        ? window.matchMedia('(prefers-reduced-transparency: reduce)')
        : null;

    function readStorage(key) {
        try {
            return window.localStorage.getItem(key);
        } catch {
            return null;
        }
    }

    function writeStorage(key, value) {
        try {
            window.localStorage.setItem(key, value);
        } catch {
            /* ignore storage restrictions */
        }
    }

    function getTheme() {
        const stored = readStorage(STORAGE_THEME);
        return VALID_THEME.has(stored) ? stored : (root.getAttribute('data-theme') || 'dark');
    }

    function getGlassMode() {
        if (rtQuery && rtQuery.matches) return 'tinted';
        const stored = readStorage(STORAGE_GLASS);
        return VALID_GLASS.has(stored) ? stored : (root.getAttribute('data-glass-mode') || 'default');
    }

    function syncControls(theme, glassMode) {
        const reduced = Boolean(rtQuery && rtQuery.matches);
        document.querySelectorAll('[data-glass-mode-btn]').forEach((btn) => {
            const mode = btn.getAttribute('data-glass-mode-btn');
            const active = mode === glassMode;
            btn.classList.toggle('active', active);
            btn.setAttribute('aria-pressed', String(active));
            btn.disabled = reduced && mode !== 'tinted';
            if (reduced && mode !== 'tinted') {
                btn.title = 'Modalità tinted forzata dalle preferenze di accessibilità';
            } else {
                btn.title = 'Trasparenza vetro: ' + mode;
            }
        });

        document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
            const next = theme === 'dark' ? 'light' : 'dark';
            btn.setAttribute('aria-label', 'Passa al tema ' + (next === 'dark' ? 'scuro' : 'chiaro'));
            btn.setAttribute('aria-pressed', String(theme === 'light'));
            const label = btn.querySelector('[data-theme-label]');
            if (label) {
                label.textContent = theme === 'dark' ? 'Light' : 'Dark';
            } else {
                btn.textContent = theme === 'dark' ? 'Light' : 'Dark';
            }
        });
    }

    function applyTheme(theme) {
        const resolved = VALID_THEME.has(theme) ? theme : 'dark';
        root.setAttribute('data-theme', resolved);
        writeStorage(STORAGE_THEME, resolved);
        syncControls(resolved, getGlassMode());
    }

    function applyGlassMode(mode) {
        const resolved = (rtQuery && rtQuery.matches)
            ? 'tinted'
            : (VALID_GLASS.has(mode) ? mode : 'default');
        root.setAttribute('data-glass-mode', resolved);
        if (!(rtQuery && rtQuery.matches)) {
            writeStorage(STORAGE_GLASS, resolved);
        }
        syncControls(getTheme(), resolved);
    }

    // Apply immediately on load to avoid FOUC
    const initialTheme = getTheme();
    const initialGlass = getGlassMode();
    root.setAttribute('data-theme', initialTheme);
    root.setAttribute('data-glass-mode', initialGlass);

    if (rtQuery && typeof rtQuery.addEventListener === 'function') {
        rtQuery.addEventListener('change', (e) => {
            if (e.matches) {
                applyGlassMode('tinted');
            } else {
                applyGlassMode(readStorage(STORAGE_GLASS) || 'default');
            }
        });
    }

    document.addEventListener('DOMContentLoaded', () => {
        syncControls(getTheme(), getGlassMode());

        document.addEventListener('click', (event) => {
            const glassBtn = event.target.closest('[data-glass-mode-btn]');
            if (glassBtn && !glassBtn.disabled) {
                applyGlassMode(glassBtn.getAttribute('data-glass-mode-btn'));
                return;
            }
            const themeBtn = event.target.closest('[data-theme-toggle]');
            if (themeBtn) {
                applyTheme(getTheme() === 'dark' ? 'light' : 'dark');
                return;
            }
            const closeLegendBtn = event.target.closest('[data-close-legend]');
            if (closeLegendBtn) {
                const details = closeLegendBtn.closest('details');
                if (details) details.open = false;
            }
        });
    });
})();
