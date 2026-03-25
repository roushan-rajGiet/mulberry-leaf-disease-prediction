/* ───────────────────────────────────────────────
   app.js — Shared JavaScript for MLD Prediction
─────────────────────────────────────────────── */

const API_BASE = 'http://localhost:5000';

/* ─── Auth Guard ─────────────────────────────── */
function requireAuth() {
  const token = sessionStorage.getItem('mld_token');
  if (!token) { window.location.href = 'index.html'; }
}

function getUser() {
  return sessionStorage.getItem('mld_user') || 'Admin';
}

function logout() {
  sessionStorage.removeItem('mld_token');
  sessionStorage.removeItem('mld_user');
  window.location.href = 'index.html';
}

/* ─── Clock ──────────────────────────────────── */
function startClock(id) {
  const el = document.getElementById(id);
  if (!el) return;
  const tick = () => {
    const now = new Date();
    el.textContent = now.toLocaleString('en-IN', {
      day: '2-digit', month: 'short', year: 'numeric',
      hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: true
    });
  };
  tick();
  setInterval(tick, 1000);
}

/* ─── Sidebar ────────────────────────────────── */
function initSidebar() {
  const sidebar = document.getElementById('sidebar');
  const mainContent = document.getElementById('mainContent');
  const toggleBtn = document.getElementById('sidebarToggle');

  if (!sidebar) return;

  const collapsed = localStorage.getItem('sidebar_collapsed') === 'true';
  if (collapsed) {
    sidebar.classList.add('collapsed');
    if (mainContent) mainContent.classList.add('expanded');
  }

  if (toggleBtn) {
    toggleBtn.addEventListener('click', () => {
      sidebar.classList.toggle('collapsed');
      if (mainContent) mainContent.classList.toggle('expanded');
      localStorage.setItem('sidebar_collapsed', sidebar.classList.contains('collapsed'));
    });
  }

  // Active nav link
  const currentPage = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-link').forEach(link => {
    const href = link.getAttribute('href');
    if (href === currentPage || (currentPage === '' && href === 'dashboard.html')) {
      link.classList.add('active');
    }
  });

  // Set user name
  const userNameEl = document.getElementById('userName');
  if (userNameEl) userNameEl.textContent = getUser();
}

/* ─── Toast Notifications ────────────────────── */
function showToast(message, type = 'success', duration = 3500) {
  const container = document.getElementById('toast-container');
  if (!container) return;

  const icons = { success: '✅', error: '❌', warning: '⚠️', info: 'ℹ️' };
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  toast.innerHTML = `<span>${icons[type] || '✅'}</span><span>${message}</span>`;
  container.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(12px)';
    toast.style.transition = 'all 0.3s ease';
    setTimeout(() => toast.remove(), 300);
  }, duration);
}

/* ─── Dropdowns ──────────────────────────────── */
function initDropdowns() {
  document.addEventListener('click', (e) => {
    const trigger = e.target.closest('[data-dropdown]');
    const allMenus = document.querySelectorAll('.dropdown-menu, .notif-panel');

    if (trigger) {
      const menuId = trigger.dataset.dropdown;
      const menu = document.getElementById(menuId);
      allMenus.forEach(m => { if (m !== menu) m.classList.add('hidden'); });
      if (menu) menu.classList.toggle('hidden');
    } else if (!e.target.closest('.dropdown-menu') && !e.target.closest('.notif-panel')) {
      allMenus.forEach(m => m.classList.add('hidden'));
    }
  });
}

/* ─── API Helpers ────────────────────────────── */
async function apiGet(path) {
  const res = await fetch(`${API_BASE}${path}`);
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  return res.json();
}

async function apiPost(path, data) {
  const res = await fetch(`${API_BASE}${path}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  });
  return res.json();
}

/* ─── Dark Mode ──────────────────────────────── */
function initTheme() {
  const theme = localStorage.getItem('mld_theme') || 'light';
  document.documentElement.setAttribute('data-theme', theme);
}

function toggleTheme() {
  const current = document.documentElement.getAttribute('data-theme');
  const next = current === 'dark' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', next);
  localStorage.setItem('mld_theme', next);
  showToast(`Switched to ${next} mode`, 'info');
}

/* ─── Init ───────────────────────────────────── */
document.addEventListener('DOMContentLoaded', () => {
  initTheme();
  initSidebar();
  initDropdowns();
  startClock('navClock');
  const userNameEl = document.getElementById('userName');
  if (userNameEl) userNameEl.textContent = getUser();
});
