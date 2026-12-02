/* Colour theme selector, VpnHood.www's three modes: Default, Light, Dark.
 *
 * The first paint is handled by the inline script in header.html, which reads the saved mode
 * (localStorage "ph_theme": light or dark; absent means Default) or a ?ph_theme= preview, and sets
 * data-theme-pref (the mode) and data-theme (the theme on screen) on <html>. Default is the page's
 * own theme, data-ph-default-theme: the system's setting on every page. This file keeps them in step:
 *   - saves a choice made in the menu (Default removes the key);
 *   - under Default on a page whose default is "system", follows the operating system live;
 *   - follows a choice made in another tab, and reads it again on a page restored by Back or
 *     Forward, which runs no script;
 *   - swaps <meta name="theme-color"> with the theme;
 *   - runs the popover on desktop (the options are inline in the mobile menu).
 *
 * The stylesheet only ever matches html[data-theme="dark"].
 */
(function () {
    'use strict';

    var KEY = 'ph_theme';
    var root = document.documentElement;
    var query = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
    var LABELS = { default: 'Default', light: 'Light', dark: 'Dark' };

    function read() {
        try {
            var saved = window.localStorage.getItem(KEY);
            if (saved === 'light' || saved === 'dark') return saved;
        } catch (e) { /* storage blocked: Default */ }
        return 'default';
    }

    function save(mode) {
        try {
            if (mode === 'default') window.localStorage.removeItem(KEY);
            else window.localStorage.setItem(KEY, mode);
        } catch (e) { /* not persisted; still applies to this page */ }
    }

    function themeOf(mode) {
        var theme = mode === 'default' ? (root.getAttribute('data-ph-default-theme') || 'light') : mode;
        if (theme === 'system') theme = query && query.matches ? 'dark' : 'light';
        return theme;
    }

    function apply(mode) {
        var theme = themeOf(mode);
        root.setAttribute('data-theme-pref', mode);
        root.setAttribute('data-theme', theme);
        var meta = document.querySelector('meta[name="theme-color"]');
        if (meta && meta.getAttribute('data-ph-' + theme)) meta.setAttribute('content', meta.getAttribute('data-ph-' + theme));
    }

    var box = document.querySelector('[data-theme-switch]');
    var button = box && box.querySelector('.theme-switch-btn');
    var radios = box ? Array.prototype.slice.call(box.querySelectorAll('.ts-input')) : [];

    function sync(mode) {
        radios.forEach(function (radio) { radio.checked = radio.value === mode; });
        if (button) {
            button.setAttribute('aria-label', (box.getAttribute('data-ph-label') || 'Colour theme: [mode]. Change theme').replace('[mode]', box.getAttribute('data-ph-label-' + mode) || LABELS[mode]));
        }
    }

    // Under Default, a page whose own theme is "system" follows the operating system.
    function onSystemChange() {
        var mode = root.getAttribute('data-theme-pref') || read();
        if (mode === 'default' && root.getAttribute('data-ph-default-theme') === 'system') apply(mode);
    }
    if (query) {
        if (query.addEventListener) query.addEventListener('change', onSystemChange);
        else if (query.addListener) query.addListener(onSystemChange);
    }

    // A choice made in another tab, and a page restored by Back or Forward.
    window.addEventListener('storage', function (event) {
        if (event.key !== KEY) return;
        var mode = read();
        apply(mode);
        sync(mode);
    });
    window.addEventListener('pageshow', function (event) {
        if (!event.persisted) return;
        var mode = read();
        apply(mode);
        sync(mode);
    });

    if (!box || !button) return;

    function isOpen() { return box.classList.contains('is-open'); }

    function setOpen(open, returnFocus) {
        box.classList.toggle('is-open', open);
        button.setAttribute('aria-expanded', open ? 'true' : 'false');
        if (open) {
            var checked = box.querySelector('.ts-input:checked') || radios[0];
            if (checked) checked.focus();
        } else if (returnFocus) {
            button.focus();
        }
    }

    button.addEventListener('click', function () { setOpen(!isOpen(), false); });

    radios.forEach(function (radio) {
        // Arrow keys move through a native radio group and select as they go, so the
        // theme previews live and the panel stays open. A pointer click or Enter
        // confirms and closes it (in the mobile menu the panel is inline and never closes).
        radio.addEventListener('change', function () {
            if (!radio.checked) return;
            save(radio.value);
            apply(radio.value);
            sync(radio.value);
        });

        radio.addEventListener('click', function (event) {
            // detail is 0 for the click the browser synthesises on an arrow key press.
            if (event.detail > 0 && isOpen()) setOpen(false, true);
        });

        radio.addEventListener('keydown', function (event) {
            if (event.key === 'Enter' && isOpen()) {
                event.preventDefault();
                setOpen(false, true);
            }
        });
    });

    box.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && isOpen()) {
            event.stopPropagation();
            setOpen(false, true);
        }
    });

    document.addEventListener('click', function (event) {
        if (isOpen() && !box.contains(event.target)) setOpen(false, false);
    });

    // Pressing the mouse on an option's label would move focus to the nearest focusable
    // ancestor (the slide-in menu container), which the focusout handler below would read as
    // "left the control" and close the panel before the click lands. Keep focus where it is.
    box.addEventListener('mousedown', function (event) {
        if (event.target.closest && event.target.closest('.ts-option')) event.preventDefault();
    });

    box.addEventListener('focusout', function (event) {
        if (isOpen() && event.relatedTarget && !box.contains(event.relatedTarget)) setOpen(false, false);
    });

    // The mode on screen: the stored one, or the previewed one (?ph_theme=), as header.html set it.
    sync(root.getAttribute('data-theme-pref') || read());
    box.classList.add('is-ready');
})();
