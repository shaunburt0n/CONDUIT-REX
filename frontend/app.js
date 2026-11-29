const byId = id => document.getElementById(id);
const sidebar = byId('sidebar');
const toggle = byId('toggle-sidebar');
const draft = byId('draft');
const messages = byId('messages');
const check = byId('check');
const connection = byId('connection');

function setSidebar(open) {
  sidebar.hidden = !open;
  toggle.setAttribute('aria-expanded', String(open));
}
setSidebar(!window.matchMedia('(max-width: 680px)').matches);
toggle.addEventListener('click', () => setSidebar(sidebar.hidden));
byId('new-chat').addEventListener('click', () => {
  draft.value = '';
  messages.replaceChildren();
  if (window.matchMedia('(max-width: 680px)').matches) setSidebar(false);
  draft.focus();
});
byId('composer').addEventListener('submit', event => event.preventDefault());

function displayMessage(label, text) {
  const item = document.createElement('article');
  item.className = 'message';
  const heading = document.createElement('small');
  heading.textContent = label;
  const body = document.createElement('div');
  body.textContent = text;
  item.append(heading, body);
  messages.append(item);
}

// The launcher opens this page with a per-launch token in the URL fragment. Keep it in
// sessionStorage (private to this origin and tab) and remove it from the address bar.
function sessionToken() {
  const launch = new URLSearchParams(location.hash.slice(1)).get('launch');
  if (launch) {
    history.replaceState(null, '', location.pathname);
    try { sessionStorage.setItem('conduit-token', launch); } catch {}
    return launch;
  }
  try { return sessionStorage.getItem('conduit-token') || ''; } catch { return ''; }
}
const token = sessionToken();

function api(path, options = {}) {
  return fetch(path, {...options, headers: {...options.headers, 'X-Conduit-Token': token}});
}

async function getStatus() {
  try {
    const response = await api('/api/status');
    if (response.status === 401) {
      connection.textContent = 'Not signed in. Restart CONDUIT to open a new session.';
      check.disabled = true;
      return;
    }
    if (!response.ok) throw new Error('Local service unavailable');
    const status = await response.json();
    byId('version').textContent = 'v' + status.version;
    connection.textContent = 'Local service connected';
    check.disabled = false;
  } catch {
    connection.textContent = 'Local service unavailable';
    check.disabled = true;
  }
}

check.addEventListener('click', async () => {
  check.disabled = true;
  try {
    const response = await api('/api/shell/check', {method: 'POST', headers: {'Content-Type': 'application/json'},
                                                      body: JSON.stringify({request_id: crypto.randomUUID()})});
    const result = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(result.detail || 'Execution check failed');
    displayMessage(result.rex_logged ? 'LOCAL · REX RECORDED' : 'LOCAL · REX NOT RECORDED', result.message.text);
  } catch (error) {
    displayMessage('LOCAL · ERROR', error.message);
  } finally {
    check.disabled = false;
  }
});
getStatus();
