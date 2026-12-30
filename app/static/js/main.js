/* ═══════════════════════════════════════════════════════════════
   INKWELL BLOG — Main JS
   ═══════════════════════════════════════════════════════════════ */

'use strict';

// ── Theme ────────────────────────────────────────────────────────
const Theme = (() => {
  const KEY = 'inkwell-theme';
  const root = document.documentElement;

  function get() {
    return localStorage.getItem(KEY) || 'light';
  }
  function set(theme) {
    root.setAttribute('data-theme', theme);
    localStorage.setItem(KEY, theme);
    const btn = document.getElementById('theme-toggle');
    if (btn) btn.innerHTML = theme === 'dark' ? '☀️' : '🌙';
  }
  function toggle() {
    set(get() === 'dark' ? 'light' : 'dark');
  }
  function init() {
    set(get());
    const btn = document.getElementById('theme-toggle');
    if (btn) btn.addEventListener('click', toggle);
  }
  return { init, set, get, toggle };
})();

// ── Flash message auto-dismiss ───────────────────────────────────
function initAlerts() {
  document.querySelectorAll('.alert-close').forEach(btn => {
    btn.addEventListener('click', () => {
      const alert = btn.closest('.alert');
      alert.style.opacity = '0';
      alert.style.transform = 'translateY(-8px)';
      alert.style.transition = 'opacity .3s, transform .3s';
      setTimeout(() => alert.remove(), 300);
    });
  });
  // Auto dismiss after 5 s
  document.querySelectorAll('.alert[data-auto-dismiss]').forEach(el => {
    setTimeout(() => {
      if (el.parentNode) {
        el.style.opacity = '0';
        setTimeout(() => el.remove(), 300);
      }
    }, 5000);
  });
}

// ── Scroll-to-top ────────────────────────────────────────────────
function initScrollTop() {
  const btn = document.querySelector('.scroll-top');
  if (!btn) return;
  window.addEventListener('scroll', () => {
    btn.classList.toggle('visible', window.scrollY > 400);
  }, { passive: true });
  btn.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
}

// ── Reading progress bar ─────────────────────────────────────────
function initReadingProgress() {
  const bar = document.querySelector('.reading-progress');
  if (!bar) return;
  window.addEventListener('scroll', () => {
    const docH   = document.documentElement.scrollHeight - window.innerHeight;
    const pct    = docH > 0 ? (window.scrollY / docH) * 100 : 0;
    bar.style.width = pct + '%';
  }, { passive: true });
}

// ── Mobile nav ───────────────────────────────────────────────────
function initMobileNav() {
  const toggle = document.querySelector('.nav-mobile-toggle');
  const nav    = document.querySelector('.navbar-nav');
  if (!toggle || !nav) return;
  toggle.addEventListener('click', () => {
    nav.classList.toggle('mobile-open');
    toggle.setAttribute('aria-expanded', nav.classList.contains('mobile-open'));
  });
  document.addEventListener('click', e => {
    if (!e.target.closest('.navbar-inner')) {
      nav.classList.remove('mobile-open');
    }
  });
}

// ── Search autocomplete ──────────────────────────────────────────
function initSearchAutocomplete() {
  const input    = document.getElementById('navbar-search-input');
  const dropdown = document.getElementById('search-dropdown');
  if (!input || !dropdown) return;

  let timer;
  input.addEventListener('input', () => {
    clearTimeout(timer);
    const q = input.value.trim();
    if (q.length < 2) { dropdown.classList.remove('show'); return; }
    timer = setTimeout(() => fetchSuggestions(q), 220);
  });

  input.addEventListener('keydown', e => {
    if (e.key === 'Enter') {
      e.preventDefault();
      window.location.href = `/search?q=${encodeURIComponent(input.value)}`;
    }
    if (e.key === 'Escape') dropdown.classList.remove('show');
  });

  document.addEventListener('click', e => {
    if (!e.target.closest('.navbar-search')) dropdown.classList.remove('show');
  });

  async function fetchSuggestions(q) {
    try {
      const res  = await fetch(`/api/search-autocomplete?q=${encodeURIComponent(q)}`);
      const data = await res.json();
      renderSuggestions(data);
    } catch (_) { /* silent */ }
  }

  function renderSuggestions(items) {
    if (!items.length) { dropdown.classList.remove('show'); return; }
    dropdown.innerHTML = items.map(item => `
      <a class="search-dropdown-item" href="/post/${item.slug}">
        <div class="title">${escHtml(item.title)}</div>
        ${item.summary ? `<div class="summary">${escHtml(item.summary.slice(0, 90))}…</div>` : ''}
      </a>
    `).join('');
    dropdown.classList.add('show');
  }
}

// ── Confirm-delete modal ─────────────────────────────────────────
function initConfirmModal() {
  const overlay = document.getElementById('confirm-modal');
  if (!overlay) return;
  const msgEl    = overlay.querySelector('#confirm-message');
  const confirmBtn = overlay.querySelector('#confirm-ok');
  let pendingForm = null;

  document.querySelectorAll('[data-confirm]').forEach(el => {
    el.addEventListener('click', e => {
      e.preventDefault();
      const form = el.closest('form') || document.getElementById(el.dataset.formId);
      pendingForm    = form;
      if (msgEl) msgEl.textContent = el.dataset.confirm || 'Are you sure?';
      overlay.classList.add('show');
    });
  });

  if (confirmBtn) {
    confirmBtn.addEventListener('click', () => {
      if (pendingForm) pendingForm.submit();
      overlay.classList.remove('show');
    });
  }

  overlay.addEventListener('click', e => {
    if (e.target === overlay) overlay.classList.remove('show');
  });

  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') overlay.classList.remove('show');
  });
}

// ── Markdown editor ──────────────────────────────────────────────
function initMarkdownEditor() {
  const editor  = document.getElementById('md-editor');
  const preview = document.getElementById('md-preview');
  if (!editor || !preview) return;

  let previewTimer;

  async function updatePreview() {
    clearTimeout(previewTimer);
    previewTimer = setTimeout(async () => {
      try {
        const res  = await fetch('/api/preview-markdown', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json',
                     'X-CSRFToken': getCsrfToken() },
          body: JSON.stringify({ text: editor.value }),
        });
        const data = await res.json();
        preview.innerHTML = data.html || '<p class="text-muted">Nothing to preview yet…</p>';
        // Highlight code blocks if highlight.js is present
        if (window.hljs) preview.querySelectorAll('pre code').forEach(b => hljs.highlightElement(b));
      } catch (_) { /* silent */ }
    }, 300);
  }

  editor.addEventListener('input', updatePreview);

  // Toolbar actions
  document.querySelectorAll('.toolbar-btn[data-action]').forEach(btn => {
    btn.addEventListener('click', () => applyFormat(editor, btn.dataset.action));
  });

  // Tab key → 2 spaces
  editor.addEventListener('keydown', e => {
    if (e.key === 'Tab') {
      e.preventDefault();
      insertAtCursor(editor, '  ');
    }
  });

  // Live-preview tab switching
  document.querySelectorAll('.editor-tab').forEach(tab => {
    tab.addEventListener('click', () => {
      document.querySelectorAll('.editor-tab').forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      const target = tab.dataset.tab;
      document.querySelectorAll('.editor-pane').forEach(p => {
        p.style.display = p.id === target ? 'block' : 'none';
      });
      if (target === 'md-preview') updatePreview();
    });
  });

  // Initial preview on load
  if (editor.value) updatePreview();
}

function applyFormat(editor, action) {
  const start = editor.selectionStart;
  const end   = editor.selectionEnd;
  const sel   = editor.value.slice(start, end);
  const before = editor.value.slice(0, start);
  const after  = editor.value.slice(end);

  const formats = {
    bold:        ['**', '**'],
    italic:      ['*', '*'],
    code:        ['`', '`'],
    codeblock:   ['```\n', '\n```'],
    h2:          ['## ', ''],
    h3:          ['### ', ''],
    link:        ['[', '](url)'],
    blockquote:  ['> ', ''],
    ul:          ['- ', ''],
    ol:          ['1. ', ''],
    strikethrough: ['~~', '~~'],
  };

  if (action === 'hr') {
    editor.value = before + '\n---\n' + after;
    editor.selectionStart = editor.selectionEnd = start + 6;
    editor.dispatchEvent(new Event('input'));
    return;
  }

  const f = formats[action];
  if (!f) return;
  const [prefix, suffix] = f;
  const replacement = prefix + (sel || 'text') + suffix;
  editor.value = before + replacement + after;
  const newPos = start + prefix.length + (sel || 'text').length;
  editor.selectionStart = start + prefix.length;
  editor.selectionEnd   = newPos;
  editor.focus();
  editor.dispatchEvent(new Event('input'));
}

function insertAtCursor(el, text) {
  const start = el.selectionStart;
  el.value = el.value.slice(0, start) + text + el.value.slice(el.selectionEnd);
  el.selectionStart = el.selectionEnd = start + text.length;
}

// ── Admin sidebar toggle (mobile) ────────────────────────────────
function initAdminSidebar() {
  const toggle  = document.getElementById('admin-sidebar-toggle');
  const sidebar = document.querySelector('.admin-sidebar');
  if (!toggle || !sidebar) return;
  toggle.addEventListener('click', () => sidebar.classList.toggle('open'));
}

// ── Character counter for textareas ─────────────────────────────
function initCharCounters() {
  document.querySelectorAll('[data-maxlen]').forEach(el => {
    const max = parseInt(el.dataset.maxlen, 10);
    const counter = document.createElement('div');
    counter.className = 'form-hint text-xs';
    el.parentNode.insertBefore(counter, el.nextSibling);
    function update() {
      const remaining = max - el.value.length;
      counter.textContent = `${remaining} characters remaining`;
      counter.style.color = remaining < 20 ? 'var(--danger)' : '';
    }
    el.addEventListener('input', update);
    update();
  });
}

// ── Smooth anchor highlight on load ─────────────────────────────
function highlightAnchor() {
  if (location.hash) {
    const el = document.querySelector(location.hash);
    if (el) {
      el.style.transition = 'background .4s';
      el.style.background = 'var(--accent-light)';
      setTimeout(() => el.style.background = '', 2000);
    }
  }
}

// ── Color picker for category form ─────────────────────────────
function initColorPicker() {
  document.querySelectorAll('.color-preview').forEach(preview => {
    const input = document.getElementById(preview.dataset.for);
    if (!input) return;
    function sync() { preview.style.background = input.value; }
    input.addEventListener('input', sync);
    sync();
  });
}

// ── Helpers ─────────────────────────────────────────────────────
function getCsrfToken() {
  const meta = document.querySelector('meta[name="csrf-token"]');
  return meta ? meta.content : '';
}

function escHtml(str) {
  return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

// ── Bootstrap ───────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  Theme.init();
  initAlerts();
  initScrollTop();
  initReadingProgress();
  initMobileNav();
  initSearchAutocomplete();
  initConfirmModal();
  initMarkdownEditor();
  initAdminSidebar();
  initCharCounters();
  highlightAnchor();
  initColorPicker();
});
