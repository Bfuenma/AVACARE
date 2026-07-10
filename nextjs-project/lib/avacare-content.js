export const avacareStyles = `
:root {
  --bg: #0b1220;
  --bg-soft: #111a2e;
  --card: #152038;
  --card-hover: #1a2844;
  --border: #243352;
  --text: #e8eef8;
  --muted: #8fa0bf;
  --accent: #3b82f6;
  --accent-soft: rgba(59, 130, 246, 0.15);
  --success: #22c55e;
  --warning: #f59e0b;
  --danger: #ef4444;
  --radius: 12px;
  --shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
  --font: "Segoe UI", system-ui, -apple-system, sans-serif;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: var(--font); background: var(--bg); color: var(--text); line-height: 1.5; }
a { color: var(--accent); text-decoration: none; }
button, input, select, textarea { font: inherit; }
.hidden { display: none !important; }
.view { min-height: 100vh; }
.container { max-width: 1200px; margin: 0 auto; padding: 24px; }
.nav { display: flex; align-items: center; justify-content: space-between; padding: 16px 24px; border-bottom: 1px solid var(--border); background: rgba(11, 18, 32, 0.9); backdrop-filter: blur(8px); position: sticky; top: 0; z-index: 100; }
.logo { display: flex; align-items: center; gap: 10px; font-weight: 700; font-size: 1.25rem; cursor: pointer; }
.logo-icon { width: 36px; height: 36px; border-radius: 10px; background: linear-gradient(135deg, #3b82f6, #8b5cf6); display: grid; place-items: center; font-size: 1.1rem; }
.nav-links { display: flex; gap: 8px; flex-wrap: wrap; }
.nav-btn { background: transparent; border: 1px solid transparent; color: var(--muted); padding: 8px 14px; border-radius: 8px; cursor: pointer; transition: all 0.2s; }
.nav-btn:hover, .nav-btn.active { color: var(--text); background: var(--accent-soft); border-color: var(--border); }
.hero { padding: 80px 24px; text-align: center; background: radial-gradient(ellipse at top, rgba(59,130,246,0.12), transparent 60%); }
.hero h1 { font-size: clamp(2rem, 5vw, 3.5rem); margin-bottom: 16px; line-height: 1.1; }
.hero p { color: var(--muted); font-size: 1.15rem; max-width: 640px; margin: 0 auto 32px; }
.hero-actions { display: flex; gap: 12px; justify-content: center; flex-wrap: wrap; }
.btn { display: inline-flex; align-items: center; gap: 8px; padding: 12px 20px; border-radius: 10px; border: 1px solid var(--border); cursor: pointer; transition: all 0.2s; font-weight: 600; }
.btn-primary { background: var(--accent); border-color: var(--accent); color: white; }
.btn-primary:hover { filter: brightness(1.1); }
.btn-secondary { background: var(--card); color: var(--text); }
.btn-secondary:hover { background: var(--card-hover); }
.btn-ghost { background: transparent; color: var(--muted); }
.btn-sm { padding: 6px 12px; font-size: 0.875rem; }
.grid { display: grid; gap: 20px; }
.grid-2 { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
.grid-3 { grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); }
.card { background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); padding: 20px; box-shadow: var(--shadow); }
.card h3 { margin-bottom: 8px; }
.card p { color: var(--muted); font-size: 0.95rem; }
.stat { text-align: center; }
.stat-value { font-size: 2rem; font-weight: 700; color: var(--accent); }
.stat-label { color: var(--muted); font-size: 0.875rem; margin-top: 4px; }
.pill { display: inline-block; padding: 4px 10px; border-radius: 999px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.03em; }
.pill-active { background: rgba(34,197,94,0.15); color: var(--success); }
.pill-pending { background: rgba(245,158,11,0.15); color: var(--warning); }
.pill-inactive { background: rgba(143,160,191,0.15); color: var(--muted); }
.pill-danger { background: rgba(239,68,68,0.15); color: var(--danger); }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; margin-bottom: 6px; font-size: 0.875rem; color: var(--muted); }
.form-group input, .form-group select, .form-group textarea { width: 100%; padding: 10px 14px; background: var(--bg-soft); border: 1px solid var(--border); border-radius: 8px; color: var(--text); }
.form-group input:focus, .form-group select:focus, .form-group textarea:focus { outline: none; border-color: var(--accent); }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
@media (max-width: 600px) { .form-row { grid-template-columns: 1fr; } }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; font-size: 0.9rem; }
th, td { padding: 12px; text-align: left; border-bottom: 1px solid var(--border); }
th { color: var(--muted); font-weight: 600; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.04em; }
tr:hover td { background: rgba(255,255,255,0.02); }
.section-title { font-size: 1.25rem; margin-bottom: 16px; display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
.dashboard-header { margin-bottom: 24px; }
.dashboard-header h2 { font-size: 1.75rem; margin-bottom: 4px; }
.dashboard-header p { color: var(--muted); }
.tabs { display: flex; gap: 4px; margin-bottom: 20px; border-bottom: 1px solid var(--border); overflow-x: auto; }
.tab { padding: 10px 16px; background: transparent; border: none; color: var(--muted); cursor: pointer; border-bottom: 2px solid transparent; white-space: nowrap; }
.tab.active { color: var(--accent); border-bottom-color: var(--accent); }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.6); display: grid; place-items: center; z-index: 1000; padding: 24px; }
.modal { background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); max-width: 640px; width: 100%; max-height: 85vh; overflow-y: auto; box-shadow: var(--shadow); }
.modal-header { padding: 20px; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center; }
.modal-body { padding: 20px; }
.modal-footer { padding: 16px 20px; border-top: 1px solid var(--border); display: flex; justify-content: flex-end; gap: 8px; }
.close-btn { background: transparent; border: none; color: var(--muted); font-size: 1.5rem; cursor: pointer; line-height: 1; }
.features { padding: 60px 24px; }
.features h2 { text-align: center; margin-bottom: 40px; font-size: 2rem; }
.feature-icon { width: 48px; height: 48px; border-radius: 12px; background: var(--accent-soft); display: grid; place-items: center; font-size: 1.5rem; margin-bottom: 12px; }
.plan-toggle { display: flex; align-items: center; gap: 12px; background: var(--bg-soft); padding: 6px; border-radius: 10px; border: 1px solid var(--border); }
.plan-toggle button { flex: 1; padding: 8px; border: none; border-radius: 8px; background: transparent; color: var(--muted); cursor: pointer; }
.plan-toggle button.active { background: var(--accent); color: white; }
.checklist-item { display: flex; align-items: center; gap: 12px; padding: 12px 0; border-bottom: 1px solid var(--border); }
.checklist-item input { width: auto; }
.transcript { background: var(--bg-soft); padding: 16px; border-radius: 8px; font-family: monospace; font-size: 0.85rem; white-space: pre-wrap; max-height: 300px; overflow-y: auto; }
.toast { position: fixed; bottom: 24px; right: 24px; background: var(--card); border: 1px solid var(--border); padding: 12px 20px; border-radius: 10px; box-shadow: var(--shadow); z-index: 2000; animation: slideIn 0.3s ease; }
@keyframes slideIn { from { transform: translateY(20px); opacity: 0; } to { transform: translateY(0); opacity: 1; } }
.footer { text-align: center; padding: 40px 24px; color: var(--muted); font-size: 0.875rem; border-top: 1px solid var(--border); }
.agent-card { display: flex; align-items: center; gap: 12px; }
.agent-avatar { width: 40px; height: 40px; border-radius: 50%; background: var(--accent-soft); display: grid; place-items: center; font-weight: 700; }
`;

export const avacareHtml = `
<style>${avacareStyles}</style>
<nav class="nav">
  <div class="logo" id="logo" onclick="window.avacare?.logoTap?.()">
    <div class="logo-icon">A</div>
    <span>AvaCare</span>
  </div>
  <div class="nav-links" id="navLinks">
    <button class="nav-btn active" data-view="landing" onclick="window.avacare?.showView?.('landing')">Home</button>
    <button class="nav-btn" data-view="apply" onclick="window.avacare?.showView?.('apply')">Apply</button>
    <button class="nav-btn" data-view="login" onclick="window.avacare?.showView?.('login')">Login</button>
  </div>
</nav>

<div id="view-landing" class="view">
  <section class="hero">
    <h1>AI-Powered Voice &amp; Messaging for Life</h1>
    <p>One number. Eight expert agents. Legal, Health, Auto, Business, Finance, Home, Family, and Travel — routed instantly by voice or text.</p>
    <div class="hero-actions">
      <button class="btn btn-primary" onclick="window.avacare?.showView?.('apply')">Get Started</button>
      <button class="btn btn-secondary" onclick="window.avacare?.showView?.('login')">Member Login</button>
    </div>
    <p style="margin-top:24px;color:var(--muted);font-size:0.95rem;">Main line: <strong id="mainNumberDisplay">+1 (555) 010-AVAC</strong></p>
  </section>
  <section class="features container">
    <h2>How AvaCare Works</h2>
    <div class="grid grid-3">
      <div class="card"><div class="feature-icon">📞</div><h3>Call or Text</h3><p>Reach your dedicated AvaCare number from any phone. Voice and SMS share one unified session.</p></div>
      <div class="card"><div class="feature-icon">🧠</div><h3>Smart Routing</h3><p>Keyword and keypad routing connects you to the right specialist agent in seconds.</p></div>
      <div class="card"><div class="feature-icon">🔒</div><h3>Verified Access</h3><p>Caller ID whitelist and 6-digit PIN verification protect your account across all channels.</p></div>
    </div>
  </section>
  <section class="container" style="padding-bottom:60px;">
    <h2 style="text-align:center;margin-bottom:32px;">Meet Your Agents</h2>
    <div class="grid grid-2" id="landingAgents"></div>
  </section>
  <footer class="footer">&copy; 2026 AvaCare. All rights reserved.</footer>
</div>

<div id="view-apply" class="view hidden">
  <div class="container" style="padding-top:40px;max-width:640px;">
    <div class="dashboard-header"><h2>Apply for AvaCare</h2><p>Join the waitlist for your personal AI assistant line.</p></div>
    <form class="card" id="applyForm" onsubmit="window.avacare?.submitApplication?.(event)">
      <div class="form-row">
        <div class="form-group"><label>First Name</label><input name="firstName" required /></div>
        <div class="form-group"><label>Last Name</label><input name="lastName" required /></div>
      </div>
      <div class="form-group"><label>Email</label><input name="email" type="email" required /></div>
      <div class="form-group"><label>Phone</label><input name="phone" type="tel" required placeholder="+1 (555) 000-0000" /></div>
      <div class="form-group"><label>Plan</label>
        <div class="plan-toggle" id="planToggle">
          <button type="button" class="active" data-plan="standard" onclick="window.avacare?.setPlan?.('standard')">Standard</button>
          <button type="button" data-plan="premium" onclick="window.avacare?.setPlan?.('premium')">Premium</button>
        </div>
      </div>
      <div class="form-group"><label>Why do you need AvaCare?</label><textarea name="reason" rows="3" required></textarea></div>
      <button type="submit" class="btn btn-primary" style="width:100%;">Submit Application</button>
    </form>
  </div>
</div>

<div id="view-login" class="view hidden">
  <div class="container" style="padding-top:80px;max-width:400px;">
    <div class="card">
      <h2 style="margin-bottom:8px;">Member Login</h2>
      <p style="color:var(--muted);margin-bottom:20px;">Enter your access code to view your dashboard.</p>
      <form onsubmit="window.avacare?.memberLogin?.(event)">
        <div class="form-group"><label>Access Code</label><input id="accessCodeInput" required placeholder="e.g. AC-1234" /></div>
        <button type="submit" class="btn btn-primary" style="width:100%;">Sign In</button>
      </form>
    </div>
  </div>
</div>

<div id="view-user" class="view hidden">
  <div class="container" style="padding-top:32px;">
    <div class="dashboard-header">
      <h2>Welcome, <span id="userName">Member</span></h2>
      <p>Your AvaCare dashboard — agents, calls, and transcripts.</p>
    </div>
    <div class="grid grid-3" style="margin-bottom:24px;" id="userStats"></div>
    <div class="section-title"><span>Your Agents</span></div>
    <div class="grid grid-2" style="margin-bottom:24px;" id="userAgents"></div>
    <div class="section-title"><span>Recent Calls</span></div>
    <div class="card table-wrap"><table><thead><tr><th>Date</th><th>Caller</th><th>Agent</th><th>Duration</th><th>Status</th><th></th></tr></thead><tbody id="userCallsTable"></tbody></table></div>
  </div>
</div>

<div id="view-admin" class="view hidden">
  <div class="container" style="padding-top:32px;">
    <div class="dashboard-header">
      <h2>Admin Console</h2>
      <p>Manage applications, users, routing, and go-live checklist.</p>
    </div>
    <div class="grid grid-3" style="margin-bottom:24px;" id="adminStats"></div>
    <div class="tabs" id="adminTabs">
      <button class="tab active" data-tab="applications" onclick="window.avacare?.switchAdminTab?.('applications')">Applications</button>
      <button class="tab" data-tab="users" onclick="window.avacare?.switchAdminTab?.('users')">Users</button>
      <button class="tab" data-tab="calls" onclick="window.avacare?.switchAdminTab?.('calls')">Calls</button>
      <button class="tab" data-tab="routing" onclick="window.avacare?.switchAdminTab?.('routing')">Routing</button>
      <button class="tab" data-tab="integrations" onclick="window.avacare?.switchAdminTab?.('integrations')">Integrations</button>
      <button class="tab" data-tab="golive" onclick="window.avacare?.switchAdminTab?.('golive')">Go Live</button>
    </div>
    <div id="adminPanel-applications" class="admin-panel card table-wrap"><table><thead><tr><th>Name</th><th>Email</th><th>Phone</th><th>Plan</th><th>Status</th><th>Actions</th></tr></thead><tbody id="applicationsTable"></tbody></table></div>
    <div id="adminPanel-users" class="admin-panel card table-wrap hidden"><table><thead><tr><th>Name</th><th>Email</th><th>Access Code</th><th>Status</th><th>Actions</th></tr></thead><tbody id="usersTable"></tbody></table></div>
    <div id="adminPanel-calls" class="admin-panel card table-wrap hidden"><table><thead><tr><th>Date</th><th>Caller</th><th>User</th><th>Agent</th><th>Duration</th><th>Actions</th></tr></thead><tbody id="callsTable"></tbody></table></div>
    <div id="adminPanel-routing" class="admin-panel card hidden">
      <div class="section-title"><span>Router Rules</span><button class="btn btn-sm btn-secondary" onclick="window.avacare?.openModal?.('modalTestRouter')">Test Router</button></div>
      <div class="table-wrap"><table><thead><tr><th>Priority</th><th>Match Type</th><th>Pattern</th><th>Agent</th><th>Active</th></tr></thead><tbody id="routingTable"></tbody></table></div>
    </div>
    <div id="adminPanel-integrations" class="admin-panel card hidden"><div id="integrationsList"></div></div>
    <div id="adminPanel-golive" class="admin-panel card hidden"><div id="goliveChecklist"></div></div>
  </div>
</div>

<div id="modalContainer"></div>
`;

export const avacareScript = `
(function () {
  const APP = { mainNumber: '+1 (555) 010-AVAC', plan: 'standard', currentUser: null, isAdmin: false, adminTapCount: 0 };
  const AGENTS = [
    { id: 'legal', name: 'Legal', keypad: '1', icon: '⚖️', keywords: ['legal','lawyer','attorney','rights','contract'], status: 'active' },
    { id: 'health', name: 'Health', keypad: '2', icon: '🏥', keywords: ['health','doctor','symptom','appointment'], status: 'active' },
    { id: 'auto', name: 'Auto', keypad: '3', icon: '🚗', keywords: ['auto','car','vehicle','insurance','repair'], status: 'active' },
    { id: 'business', name: 'Business', keypad: '4', icon: '💼', keywords: ['business','startup','tax','invoice'], status: 'active' },
    { id: 'finance', name: 'Finance', keypad: '5', icon: '💰', keywords: ['finance','budget','invest','loan'], status: 'active' },
    { id: 'home', name: 'Home', keypad: '6', icon: '🏠', keywords: ['home','repair','plumber','electric'], status: 'active' },
    { id: 'family', name: 'Family', keypad: '7', icon: '👨‍👩‍👧', keywords: ['family','child','school','care'], status: 'active' },
    { id: 'travel', name: 'Travel', keypad: '8', icon: '✈️', keywords: ['travel','flight','hotel','trip'], status: 'active' }
  ];
  const ROUTER_RULES = AGENTS.flatMap((a, i) => [
    { priority: i * 2 + 1, type: 'keypad', pattern: a.keypad, agent: a.name, active: true },
    { priority: i * 2 + 2, type: 'keyword', pattern: a.keywords.join('|'), agent: a.name, active: true }
  ]);
  const FALLBACK_MSG = 'I could not determine which agent you need. Press 1 for Legal, 2 for Health, 3 for Auto, 4 for Business, 5 for Finance, 6 for Home, 7 for Family, or 8 for Travel.';
  let APPLICATIONS = [
    { id: 'app1', firstName: 'Jane', lastName: 'Doe', email: 'jane@example.com', phone: '+15551234567', plan: 'premium', reason: 'Need health routing', status: 'pending', createdAt: '2026-07-08' }
  ];
  let USERS = [
    { id: 'u1', firstName: 'Jane', lastName: 'Doe', email: 'jane@example.com', accessCode: 'AC-4821', status: 'active', agents: ['Health', 'Legal'], subscriptionStatus: 'active' }
  ];
  let CALLS = [
    { id: 'c1', date: '2026-07-09 14:32', caller: '+15559876543', userId: 'u1', agent: 'Health', duration: '4:12', status: 'completed' },
    { id: 'c2', date: '2026-07-09 10:15', caller: '+15551112222', userId: 'u1', agent: 'Legal', duration: '2:45', status: 'completed' }
  ];
  const TRANSCRIPTS = {
    c1: 'Caller: I have a headache and fever.\\nAgent (Health): I can help assess your symptoms. How long have you had the fever?\\nCaller: About two days.\\nAgent: I recommend scheduling a doctor visit. Would you like me to find nearby clinics?',
    c2: 'Caller: I need help reviewing a lease agreement.\\nAgent (Legal): I can provide general legal information. What specific clause concerns you?'
  };
  const INTEGRATIONS = [
    { name: 'Twilio Voice/SMS', status: 'connected', lastCheck: '2026-07-10' },
    { name: 'Vapi', status: 'connected', lastCheck: '2026-07-10' },
    { name: 'Retell', status: 'pending', lastCheck: '2026-07-09' },
    { name: 'BlueBubbles', status: 'connected', lastCheck: '2026-07-10' }
  ];
  const GOLIVE = [
    { id: 'g1', label: 'Twilio number provisioned', done: true },
    { id: 'g2', label: 'Webhook signatures verified', done: true },
    { id: 'g3', label: 'PIN verification flow tested', done: false },
    { id: 'g4', label: 'Cross-channel session locks tested', done: false },
    { id: 'g5', label: 'All 8 agents configured', done: true },
    { id: 'g6', label: 'Production database migrated', done: false }
  ];

  function pillFor(status) {
    const map = { active: 'pill-active', pending: 'pill-pending', completed: 'pill-active', inactive: 'pill-inactive', connected: 'pill-active', rejected: 'pill-danger' };
    return '<span class="pill ' + (map[status] || 'pill-inactive') + '">' + status + '</span>';
  }
  function toast(msg) {
    const el = document.createElement('div');
    el.className = 'toast';
    el.textContent = msg;
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 3000);
  }
  function showView(name) {
    document.querySelectorAll('.view').forEach(v => v.classList.add('hidden'));
    const el = document.getElementById('view-' + name);
    if (el) el.classList.remove('hidden');
    syncNav(name);
    if (name === 'landing') renderLandingAgents();
    if (name === 'user') renderUserDashboard();
    if (name === 'admin') renderAdminDashboard();
  }
  function syncNav(view) {
    document.querySelectorAll('.nav-btn').forEach(btn => {
      btn.classList.toggle('active', btn.dataset.view === view);
    });
    const adminNav = document.getElementById('adminNavBtn');
    if (adminNav) adminNav.classList.toggle('hidden', !APP.isAdmin);
  }
  function openModal(id, content) {
    const container = document.getElementById('modalContainer');
    if (id === 'modalTestRouter') {
      container.innerHTML = '<div class="modal-overlay" onclick="window.avacare.closeModal(event)"><div class="modal" onclick="event.stopPropagation()"><div class="modal-header"><h3>Test Router</h3><button class="close-btn" onclick="window.avacare.closeModal()">&times;</button></div><div class="modal-body"><div class="form-group"><label>Input (text or keypad digit)</label><input id="routerTestInput" placeholder="e.g. health or 2" /></div><button class="btn btn-primary" onclick="window.avacare.runRouterTest()">Run Test</button><div id="routerTestResult" style="margin-top:16px;"></div></div></div></div>';
    } else if (content) {
      container.innerHTML = '<div class="modal-overlay" onclick="window.avacare.closeModal(event)"><div class="modal" onclick="event.stopPropagation()"><div class="modal-header"><h3>Transcript</h3><button class="close-btn" onclick="window.avacare.closeModal()">&times;</button></div><div class="modal-body"><div class="transcript">' + content + '</div></div></div></div>';
    }
  }
  function closeModal(e) {
    if (e && e.target !== e.currentTarget) return;
    document.getElementById('modalContainer').innerHTML = '';
  }
  function authorizeIncomingCall(callerNumber) {
    const user = USERS.find(u => u.status === 'active' && u.subscriptionStatus === 'active');
    if (!user) return { authorized: false, reason: 'No active subscription found for caller.' };
    return { authorized: true, userId: user.id, userName: user.firstName + ' ' + user.lastName };
  }
  function routeToAgent(input) {
    const text = (input || '').toLowerCase().trim();
    if (/^[1-8]$/.test(text)) {
      const agent = AGENTS.find(a => a.keypad === text);
      if (agent) return { matched: true, agent: agent.name, method: 'keypad' };
    }
    for (const agent of AGENTS) {
      if (agent.keywords.some(kw => text.includes(kw))) {
        return { matched: true, agent: agent.name, method: 'keyword' };
      }
    }
    return { matched: false, message: FALLBACK_MSG };
  }
  function runRouterTest() {
    const input = document.getElementById('routerTestInput')?.value || '';
    const result = routeToAgent(input);
    const el = document.getElementById('routerTestResult');
    if (!el) return;
    if (result.matched) {
      el.innerHTML = '<div class="card" style="background:var(--accent-soft);"><strong>Matched:</strong> ' + result.agent + ' via ' + result.method + '</div>';
    } else {
      el.innerHTML = '<div class="card" style="background:rgba(245,158,11,0.1);">' + result.message + '</div>';
    }
  }
  function setPlan(plan) {
    APP.plan = plan;
    document.querySelectorAll('#planToggle button').forEach(b => b.classList.toggle('active', b.dataset.plan === plan));
  }
  function submitApplication(e) {
    e.preventDefault();
    const form = e.target;
    const app = {
      id: 'app' + Date.now(),
      firstName: form.firstName.value,
      lastName: form.lastName.value,
      email: form.email.value,
      phone: form.phone.value,
      plan: APP.plan,
      reason: form.reason.value,
      status: 'pending',
      createdAt: new Date().toISOString().slice(0, 10)
    };
    APPLICATIONS.push(app);
    toast('Application submitted successfully!');
    form.reset();
    showView('landing');
  }
  function memberLogin(e) {
    e.preventDefault();
    const code = document.getElementById('accessCodeInput').value.trim();
    const user = USERS.find(u => u.accessCode === code && u.status === 'active');
    if (!user) { toast('Invalid access code.'); return; }
    APP.currentUser = user;
    APP.isAdmin = false;
    document.getElementById('userName').textContent = user.firstName;
    showView('user');
    toast('Welcome back, ' + user.firstName + '!');
  }
  function adminLogin() {
    APP.isAdmin = true;
    APP.currentUser = null;
    if (!document.getElementById('adminNavBtn')) {
      const btn = document.createElement('button');
      btn.id = 'adminNavBtn';
      btn.className = 'nav-btn';
      btn.dataset.view = 'admin';
      btn.textContent = 'Admin';
      btn.onclick = () => showView('admin');
      document.getElementById('navLinks').appendChild(btn);
    }
    showView('admin');
    toast('Admin access granted.');
  }
  function logoTap() {
    APP.adminTapCount++;
    if (APP.adminTapCount >= 5) { APP.adminTapCount = 0; adminLogin(); }
  }
  function renderLandingAgents() {
    const el = document.getElementById('landingAgents');
    if (!el) return;
    el.innerHTML = AGENTS.map(a => '<div class="card agent-card"><div class="agent-avatar">' + a.icon + '</div><div><h3>' + a.name + '</h3><p>Press ' + a.keypad + ' or say: ' + a.keywords.slice(0,3).join(', ') + '</p></div></div>').join('');
  }
  function renderUserDashboard() {
    const user = APP.currentUser;
    if (!user) return;
    const userCalls = CALLS.filter(c => c.userId === user.id);
    document.getElementById('userStats').innerHTML = [
      { v: user.agents.length, l: 'Active Agents' },
      { v: userCalls.length, l: 'Total Calls' },
      { v: userCalls.filter(c => c.status === 'completed').length, l: 'Completed' }
    ].map(s => '<div class="card stat"><div class="stat-value">' + s.v + '</div><div class="stat-label">' + s.l + '</div></div>').join('');
    document.getElementById('userAgents').innerHTML = user.agents.map(name => {
      const a = AGENTS.find(x => x.name === name);
      return '<div class="card agent-card"><div class="agent-avatar">' + (a?.icon || '🤖') + '</div><div><h3>' + name + '</h3><p>Keypad: ' + (a?.keypad || '-') + '</p>' + pillFor('active') + '</div></div>';
    }).join('');
    document.getElementById('userCallsTable').innerHTML = userCalls.map(c =>
      '<tr><td>' + c.date + '</td><td>' + c.caller + '</td><td>' + c.agent + '</td><td>' + c.duration + '</td><td>' + pillFor(c.status) + '</td><td><button class="btn btn-sm btn-ghost" onclick="window.avacare.viewTranscript(\\'' + c.id + '\\')">View</button></td></tr>'
    ).join('') || '<tr><td colspan="6" style="color:var(--muted)">No calls yet.</td></tr>';
  }
  function renderAdminDashboard() {
    document.getElementById('adminStats').innerHTML = [
      { v: APPLICATIONS.filter(a => a.status === 'pending').length, l: 'Pending Apps' },
      { v: USERS.length, l: 'Users' },
      { v: CALLS.length, l: 'Calls' },
      { v: GOLIVE.filter(g => g.done).length + '/' + GOLIVE.length, l: 'Go-Live' }
    ].map(s => '<div class="card stat"><div class="stat-value">' + s.v + '</div><div class="stat-label">' + s.l + '</div></div>').join('');
    renderApplications();
    renderUsers();
    renderCalls();
    renderRouting();
    renderIntegrations();
    renderGolive();
  }
  function renderApplications() {
    document.getElementById('applicationsTable').innerHTML = APPLICATIONS.map(a =>
      '<tr><td>' + a.firstName + ' ' + a.lastName + '</td><td>' + a.email + '</td><td>' + a.phone + '</td><td>' + a.plan + '</td><td>' + pillFor(a.status) + '</td><td>' +
      (a.status === 'pending' ? '<button class="btn btn-sm btn-primary" onclick="window.avacare.approveApp(\\'' + a.id + '\\')">Approve</button> <button class="btn btn-sm btn-ghost" onclick="window.avacare.rejectApp(\\'' + a.id + '\\')">Reject</button>' : '-') +
      '</td></tr>'
    ).join('');
  }
  function renderUsers() {
    document.getElementById('usersTable').innerHTML = USERS.map(u =>
      '<tr><td>' + u.firstName + ' ' + u.lastName + '</td><td>' + u.email + '</td><td><code>' + u.accessCode + '</code></td><td>' + pillFor(u.status) + '</td><td><button class="btn btn-sm btn-secondary" onclick="window.avacare.resetAccessCode(\\'' + u.id + '\\')">Reset Code</button></td></tr>'
    ).join('');
  }
  function renderCalls() {
    document.getElementById('callsTable').innerHTML = CALLS.map(c => {
      const user = USERS.find(u => u.id === c.userId);
      return '<tr><td>' + c.date + '</td><td>' + c.caller + '</td><td>' + (user ? user.firstName + ' ' + user.lastName : '-') + '</td><td>' + c.agent + '</td><td>' + c.duration + '</td><td><button class="btn btn-sm btn-ghost" onclick="window.avacare.viewTranscript(\\'' + c.id + '\\')">Transcript</button></td></tr>';
    }).join('');
  }
  function renderRouting() {
    document.getElementById('routingTable').innerHTML = ROUTER_RULES.map(r =>
      '<tr><td>' + r.priority + '</td><td>' + r.type + '</td><td>' + r.pattern + '</td><td>' + r.agent + '</td><td>' + pillFor(r.active ? 'active' : 'inactive') + '</td></tr>'
    ).join('');
  }
  function renderIntegrations() {
    document.getElementById('integrationsList').innerHTML = INTEGRATIONS.map(i =>
      '<div class="checklist-item"><span style="flex:1"><strong>' + i.name + '</strong><br><small style="color:var(--muted)">Last check: ' + i.lastCheck + '</small></span>' + pillFor(i.status === 'connected' ? 'active' : 'pending') + '</div>'
    ).join('');
  }
  function renderGolive() {
    document.getElementById('goliveChecklist').innerHTML = GOLIVE.map(g =>
      '<div class="checklist-item"><input type="checkbox" ' + (g.done ? 'checked' : '') + ' onchange="window.avacare.toggleGolive(\\'' + g.id + '\\', this.checked)" /><span>' + g.label + '</span></div>'
    ).join('');
  }
  function switchAdminTab(tab) {
    document.querySelectorAll('#adminTabs .tab').forEach(t => t.classList.toggle('active', t.dataset.tab === tab));
    document.querySelectorAll('.admin-panel').forEach(p => p.classList.add('hidden'));
    document.getElementById('adminPanel-' + tab)?.classList.remove('hidden');
  }
  function approveApp(id) {
    const app = APPLICATIONS.find(a => a.id === id);
    if (!app) return;
    app.status = 'approved';
    const code = 'AC-' + Math.floor(1000 + Math.random() * 9000);
    USERS.push({ id: 'u' + Date.now(), firstName: app.firstName, lastName: app.lastName, email: app.email, accessCode: code, status: 'active', agents: ['Health', 'Legal'], subscriptionStatus: 'active' });
    toast('Approved! Access code: ' + code);
    renderAdminDashboard();
  }
  function rejectApp(id) {
    const app = APPLICATIONS.find(a => a.id === id);
    if (app) { app.status = 'rejected'; toast('Application rejected.'); renderAdminDashboard(); }
  }
  function resetAccessCode(id) {
    const user = USERS.find(u => u.id === id);
    if (user) { user.accessCode = 'AC-' + Math.floor(1000 + Math.random() * 9000); toast('New code: ' + user.accessCode); renderUsers(); }
  }
  function toggleGolive(id, done) {
    const item = GOLIVE.find(g => g.id === id);
    if (item) item.done = done;
  }
  function viewTranscript(callId) {
    const text = TRANSCRIPTS[callId] || 'No transcript available.';
    openModal('transcript', text);
  }

  window.avacare = {
    showView, syncNav, openModal, closeModal, authorizeIncomingCall, routeToAgent,
    runRouterTest, setPlan, submitApplication, memberLogin, adminLogin, logoTap,
    switchAdminTab, approveApp, rejectApp, resetAccessCode, toggleGolive, viewTranscript
  };

  renderLandingAgents();
  const mainEl = document.getElementById('mainNumberDisplay');
  if (mainEl) mainEl.textContent = APP.mainNumber;
})();
`;
