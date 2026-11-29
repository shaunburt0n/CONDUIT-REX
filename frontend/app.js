const byId = id => document.getElementById(id);
const draft = byId('draft');
const messages = byId('messages');
const check = byId('check');
const connection = byId('connection');
const scrim = byId('scrim');

// ---- Panels: inline on wide screens, drawers over the chat on narrower ones ----
const panels = {
  chats: {panel: byId('chats'), toggle: byId('toggle-chats'), overlay: window.matchMedia('(max-width: 760px)')},
  rex: {panel: byId('rex'), toggle: byId('toggle-rex'), overlay: window.matchMedia('(max-width: 1100px)')},
};

function setPanel(name, open) {
  const {panel, toggle} = panels[name];
  panel.hidden = !open;
  toggle.setAttribute('aria-expanded', String(open));
  scrim.hidden = !Object.values(panels).some(p => !p.panel.hidden && p.overlay.matches);
}
function closeOverlays() {
  for (const [name, p] of Object.entries(panels)) if (p.overlay.matches) setPanel(name, false);
}
function resetPanels() {
  for (const [name, p] of Object.entries(panels)) setPanel(name, !p.overlay.matches);
}
for (const [name, p] of Object.entries(panels)) {
  p.toggle.addEventListener('click', () => {
    const open = p.panel.hidden;
    if (open) closeOverlays();  // only one drawer at a time over the chat
    setPanel(name, open);
  });
  p.overlay.addEventListener('change', resetPanels);
}
scrim.addEventListener('click', closeOverlays);
document.addEventListener('keydown', event => { if (event.key === 'Escape') closeOverlays(); });
resetPanels();

// ---- Composer: one line that grows with the text, up to the CSS max-height ----
function fitDraft() {
  draft.style.height = 'auto';
  draft.style.height = draft.scrollHeight + 'px';
}
draft.addEventListener('input', fitDraft);
byId('composer').addEventListener('submit', event => event.preventDefault());

byId('new-chat').addEventListener('click', () => {
  draft.value = '';
  fitDraft();
  messages.replaceChildren();
  closeOverlays();
  draft.focus();
});

function displayMessage(kind, label, text) {
  const item = document.createElement('article');
  item.className = 'message ' + kind;
  const heading = document.createElement('span');
  heading.className = 'message-label';
  heading.textContent = label;
  const body = document.createElement('div');
  body.textContent = text;
  item.append(heading, body);
  messages.append(item);
  item.scrollIntoView({block: 'nearest'});
}

// ---- Session token: the launcher opens this page with a per-launch token in the URL fragment.
// Keep it in sessionStorage (private to this origin and tab) and remove it from the address bar.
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

function setConnection(state, text) {
  connection.dataset.state = state;
  connection.textContent = text;
}

// ---- REX panel ----
const usd = value => value === null || value === undefined ? 'n/a' : '$' + Number(value).toFixed(value > 0 && value < 0.01 ? 4 : 2);

function showRex(event, logged) {
  byId('rex-empty').hidden = true;
  byId('rex-details').hidden = false;
  byId('rex-route').textContent = event.route;
  byId('rex-operation').textContent = event.operation;
  byId('rex-calls').textContent = String(event.provider_calls);
  byId('rex-cost').textContent = usd(event.inference_cost_usd) + ' ' + event.cost_basis;
  byId('rex-duration').textContent = Number(event.duration_ms).toFixed(1) + ' ms';
  const status = byId('rex-status');
  status.textContent = event.error ? `${event.status} (${event.error})` : event.status;
  status.className = event.status === 'success' ? 'ok' : 'bad';
  const loggedCell = byId('rex-logged');
  loggedCell.textContent = logged ? 'yes' : 'NO (log write failed)';
  loggedCell.className = logged ? 'ok' : 'bad';
}

// Text bar such as [███░░░░░░░░░░░░░░░░░] for spend against a limit.
function bar(spent, limit) {
  if (!limit) return '';
  const filled = Math.min(20, Math.round((spent / limit) * 20));
  return '[' + '█'.repeat(filled) + '░'.repeat(20 - filled) + ']';
}

async function loadBudget() {
  const empty = byId('budget-empty');
  try {
    const response = await api('/api/budget');
    if (!response.ok) throw new Error();
    const {limits, spent} = await response.json();
    const limitText = value => value === null ? 'no limit' : usd(value);
    byId('budget-today').textContent = `${usd(spent.today_usd)} / ${limitText(limits.daily_usd)}`;
    byId('budget-today-bar').textContent = bar(spent.today_usd, limits.daily_usd);
    byId('budget-month').textContent = `${usd(spent.month_usd)} / ${limitText(limits.monthly_usd)}`;
    byId('budget-month-bar').textContent = bar(spent.month_usd, limits.monthly_usd);
    byId('budget-request').textContent = limitText(limits.per_request_usd);
    byId('budget-action').textContent = limits.on_limit;
    empty.hidden = true;
    byId('budget-details').hidden = false;
  } catch {
    empty.textContent = 'Budget unavailable.';
    empty.hidden = false;
    byId('budget-details').hidden = true;
  }
}

async function getStatus() {
  try {
    const response = await api('/api/status');
    if (response.status === 401) {
      setConnection('error', '● NOT SIGNED IN');
      byId('welcome').querySelector('.muted').textContent = 'Not signed in. Restart CONDUIT to open a new session.';
      byId('budget-empty').textContent = 'Not signed in.';
      check.disabled = true;
      return;
    }
    if (!response.ok) throw new Error('Local service unavailable');
    const status = await response.json();
    byId('version').textContent = 'v' + status.version;
    byId('rex-schema').textContent = 'REX schema ' + status.rex_schema;
    setConnection('online', '● ONLINE');
    check.disabled = false;
    loadBudget();
  } catch {
    setConnection('error', '● OFFLINE');
    byId('budget-empty').textContent = 'Budget unavailable.';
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
    const event = result.rex || {};
    displayMessage('local', `LOCAL · ${event.operation || 'local'} · no AI`, result.message.text);
    if (event.route) showRex(event, result.rex_logged);  // results stored before 0.0.3 lack the event details
  } catch (error) {
    displayMessage('error', 'LOCAL · ERROR', error.message);
  } finally {
    check.disabled = false;
    loadBudget();
  }
});
getStatus();
