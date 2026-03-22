/**
 * Face Recognition Attendance System - Frontend JavaScript
 * KKR GenAI Innovations | https://kkrgenaiinnovations.com/
 */

// ── Live Clock ───────────────────────────────────────────────
function updateClock() {
    const now = new Date();
    const clockEl = document.getElementById('clock');
    if (clockEl) {
        clockEl.textContent = now.toLocaleTimeString('en-IN', {
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit'
        });
    }
}

// Start clock immediately and update every second
updateClock();
setInterval(updateClock, 1000);

// ── Auto Refresh ─────────────────────────────────────────────
// Refresh dashboard every 30 seconds to show new attendance
const AUTO_REFRESH_INTERVAL = 30000;
setTimeout(() => {
    if (window.location.pathname === '/') {
        location.reload();
    }
}, AUTO_REFRESH_INTERVAL);

// ── API Polling ──────────────────────────────────────────────
async function fetchLiveAttendance() {
    try {
        const response = await fetch('/api/attendance/today');
        const data = await response.json();

        // Update present count
        const presentEl = document.getElementById('present-count');
        if (presentEl) presentEl.textContent = data.present;

        // Update absent count
        const absentEl = document.getElementById('absent-count');
        if (absentEl) absentEl.textContent = data.total - data.present;

        // Update percentage
        const percentEl = document.getElementById('percent');
        if (percentEl && data.total > 0) {
            percentEl.textContent = Math.round(data.present / data.total * 100) + '%';
        }

    } catch (err) {
        // Silent fail - network issues
    }
}

// Poll API every 10 seconds
setInterval(fetchLiveAttendance, 10000);

// ── Notification ─────────────────────────────────────────────
function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 25px;
        border-radius: 8px;
        font-size: 0.9rem;
        z-index: 1000;
        animation: slideIn 0.3s ease;
        ${type === 'success'
            ? 'background: #00ff8822; color: #00ff88; border: 1px solid #00ff8844;'
            : 'background: #ff475722; color: #ff4757; border: 1px solid #ff475744;'
        }
    `;
    notification.textContent = message;
    document.body.appendChild(notification);

    setTimeout(() => {
        notification.remove();
    }, 3000);
}
