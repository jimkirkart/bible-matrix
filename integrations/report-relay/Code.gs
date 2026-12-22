/* Google Apps Script: turns each report sent from the website into a GitHub issue.
   Setup instructions: README.md in this folder. The GitHub key is kept only in this script's
   properties (Project Settings > Script properties > GITHUB_TOKEN); never write it in this file. */

const REPO = 'jimkirkart/bible-matrix';
const SITE = 'https://jimkirkart.github.io/bible-matrix/';
const MAX_PER_HOUR = 10; // further reports stay in the Google Form and open no issue
const MAX_PER_DAY = 40;

const FIELDS = ['kind', 'passage', 'id', 'selected', 'description', 'steps', 'page', 'browser'];
const KINDS = {
  text: {label: 'text', color: '7a1426', title: 'Text', about: 'The wording or content of a passage or record'},
  bug: {label: 'bug', color: 'd73a4a', title: 'Bug', about: "Something isn't working"},
  feature: {label: 'enhancement', color: 'a2eeef', title: 'Feature', about: 'New feature or request'}
};
const PUBLIC = {label: 'public report', color: 'ededed', about: 'Sent by a reader from the website; not verified'};

/* Run once, by hand. Running it again is safe: it reuses the same form and trigger. */
function setUp() {
  const props = PropertiesService.getScriptProperties();
  if (!props.getProperty('GITHUB_TOKEN')) throw new Error('Add the GitHub key first: Project Settings > Script properties > GITHUB_TOKEN.');
  for (const l of [KINDS.text, KINDS.bug, KINDS.feature, PUBLIC]) {
    const r = github('labels', {name: l.label, color: l.color, description: l.about});
    if (r.code !== 201 && r.code !== 422) throw new Error('GitHub refused the key (code ' + r.code + '). Check that it covers ' + REPO + ' and has the permission Issues: Read and write. ' + r.text);
  }

  let form;
  if (props.getProperty('FORM_ID')) form = FormApp.openById(props.getProperty('FORM_ID'));
  else {
    form = FormApp.create('Holy Bible matrix: reader reports');
    props.setProperty('FORM_ID', form.getId());
    for (const f of FIELDS) form.addParagraphTextItem().setTitle(f);
  }
  form.setCollectEmail(false).setLimitOneResponsePerUser(false);
  if (form.setPublished) form.setPublished(true);
  form.setAcceptingResponses(true);

  if (!ScriptApp.getProjectTriggers().some(t => t.getHandlerFunction() === 'onReport')) ScriptApp.newTrigger('onReport').forForm(form).onFormSubmit().create();

  // A prefilled address is the only place where Google states the name of each field.
  const response = form.createResponse();
  for (const item of form.getItems()) response.withItemResponse(item.asParagraphTextItem().createResponse('field-' + item.getTitle()));
  const fields = {};
  for (const m of response.toPrefilledUrl().matchAll(/(entry\.\d+)=field-(\w+)/g)) fields[m[2]] = m[1];
  if (FIELDS.some(f => !fields[f])) throw new Error('The form does not have all of its fields. Delete the script property FORM_ID and run setUp again.');
  const view = form.getPublishedUrl();

  console.log('Replace the whole text of site/assets/js/report-config.js with the following:\n\nwindow.REPORT_FORM = ' + JSON.stringify({action: view.replace(/\/viewform.*$/, '/formResponse'), fields}, null, 2) + ';\n');

  // Visit the form as a stranger would: a redirect to the sign-in page means that readers could not send reports.
  const visit = UrlFetchApp.fetch(view, {followRedirects: false, muteHttpExceptions: true});
  if (visit.getResponseCode() === 200) console.log('The form is open to everyone. Setup is complete.');
  else console.log('ONE STEP REMAINS: the form is not yet open to everyone. Open ' + form.getEditUrl() + ', select Publish (or the responder settings), set Responders to "Anyone with the link", and run setUp again.');
}

/* Runs by itself whenever a report arrives. It also sends any earlier report that GitHub did not accept at the time. */
function onReport(event) {
  const lock = LockService.getScriptLock();
  lock.waitLock(120000);
  try {
    const props = PropertiesService.getScriptProperties();
    const state = JSON.parse(props.getProperty('STATE') || '{"since":0,"done":[],"seen":[],"hour":"","inHour":0,"day":"","inDay":0}');
    const waiting = FormApp.openById(props.getProperty('FORM_ID')).getResponses(new Date(Math.max(0, state.since - 1000)));
    if (event && event.response && !waiting.some(r => r.getId() === event.response.getId())) waiting.push(event.response);
    waiting.sort((a, b) => a.getTimestamp() - b.getTimestamp());
    for (const r of waiting) {
      if (state.done.includes(r.getId())) continue;
      handle(read(r), state); // an error here leaves the report waiting for the next run
      state.done = state.done.concat(r.getId()).slice(-40);
      state.since = Math.max(state.since, r.getTimestamp().getTime());
      props.setProperty('STATE', JSON.stringify(state));
    }
  } finally { lock.releaseLock(); }
}

function read(response) {
  const v = {};
  for (const i of response.getItemResponses()) v[i.getItem().getTitle()] = String(i.getResponse() || '').trim();
  return v;
}

function handle(v, state) {
  if (!KINDS[v.kind] || !v.description) return; // not sent by the website's form
  const print = Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.MD5, [v.kind, v.passage, v.selected, v.description].join('\n'), Utilities.Charset.UTF_8));
  if (state.seen.includes(print)) return; // the same report again

  const now = new Date().toISOString(), hour = now.slice(0, 13), day = now.slice(0, 10);
  if (state.hour !== hour) { state.hour = hour; state.inHour = 0; }
  if (state.day !== day) { state.day = day; state.inDay = 0; state.told = false; }
  if (state.inHour >= MAX_PER_HOUR || state.inDay >= MAX_PER_DAY) {
    if (!state.told) {
      open({title: 'Reader reports exceeded the limit on ' + day, body: 'More than ' + MAX_PER_HOUR + ' reports in an hour, or ' + MAX_PER_DAY + ' in a day, arrived from the website. The reports beyond the limit opened no issue. They are kept under Responses in the Google Form.', labels: [PUBLIC.label]});
      state.told = true;
    }
    return;
  }
  open(issue(v));
  state.inHour++; state.inDay++;
  state.seen = state.seen.concat(print).slice(-40);
}

function issue(v) {
  const k = KINDS[v.kind], part = (name, s, max) => s ? '### ' + name + '\n\n' + plain(s.slice(0, max)) + '\n\n' : '';
  const line = s => s.replace(/\s+/g, ' ').trim();
  const about = v.kind === 'text' && v.passage ? line(v.passage).slice(0, 100) + ': ' : '';
  const start = line(v.description), title = k.title + ': ' + about + (start.length > 70 ? start.slice(0, 70).replace(/\s\S*$/, '') + '…' : start);
  const page = /^[\w-]+\.html(#[\w:.,|%~-]*)?$/.test(v.page || '') ? '[' + v.page.replace(/([_|~])/g, '\\$1') + '](' + SITE + v.page.replace(/\|/g, '%7C') + ')' : plain((v.page || '').slice(0, 300));
  let body = part('Passage', v.passage && v.passage + (v.id ? ' (record ' + v.id + ')' : ''), 300)
    + part('Selected text', v.selected, 1000)
    + part(v.kind === 'text' ? 'What is wrong' : v.kind === 'bug' ? 'What went wrong' : 'Requested feature', v.description, 5000)
    + part('Steps to reproduce', v.steps, 3000)
    + (page ? '### Page\n\n' + page + '\n\n' : '')
    + part('Browser', v.browser, 400);
  body += '---\n_Sent by a reader through the website’s report form. The sender is not known and the content is not verified._';
  return {title: title.replace(/@/g, '@\u200b'), body, labels: [k.label, PUBLIC.label]};
}

/* Shows a reader's words exactly as typed: no formatting, links, images, notifications (@name) or references (#1). */
function plain(s) {
  return s.replace(/\r\n?/g, '\n')
    .replace(/[\\`*_{}\[\]()<>#+.!|~&$-]/g, '\\$&')
    .replace(/[@#]/g, '$&\u200b')
    .replace(/:\/\//g, ':\u200b//').replace(/www\\\./gi, '$&\u200b')
    .split('\n').map(l => l.trim()).join('  \n').trim();
}

function open(data) {
  const r = github('issues', data);
  if (r.code !== 201) throw new Error('GitHub did not accept the report (code ' + r.code + '). It stays in the form and is sent again with the next report. ' + r.text);
}

function github(path, data) {
  const r = UrlFetchApp.fetch('https://api.github.com/repos/' + REPO + '/' + path, {
    method: 'post', contentType: 'application/json', payload: JSON.stringify(data), muteHttpExceptions: true,
    headers: {Authorization: 'Bearer ' + PropertiesService.getScriptProperties().getProperty('GITHUB_TOKEN'), Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'}
  });
  return {code: r.getResponseCode(), text: r.getContentText().slice(0, 300)};
}
