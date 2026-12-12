/**
 * HT Publish – chốt video → chọn kênh → caption → tự đăng / hẹn giờ → cập nhật Master → hiệu quả theo loại content.
 *
 * Dán file này (và HtpSidebar.html) vào project Apps Script gắn với Sheet "HTA + HPF Master Content Tracker".
 * Mọi hàm đều có tiền tố htp, không đụng vào code đang chạy.
 * Chạy htpSetup() một lần: tạo tab Publish Queue + Performance, menu "HT Publish", trigger 5 phút & hằng ngày.
 *
 * Script Properties (Project Settings → Script properties):
 *   TT_CLIENT_KEY, TT_CLIENT_SECRET         – app TikTok (giống bot TikTok)
 *   HTP_TT_<ACC>                            – token TikTok cho từng account, tạo bằng htpTikTokAuthUrl / htpTikTokSaveCode
 *   HTP_META_<ACC>                          – JSON {"page_id":"…","page_token":"…","ig_user_id":"…"}
 *   <ACC> = mã ở cột Platform Account của Master (HTA, HPF, HFA, TLG, HFI…), viết hoa.
 * Config tab (tùy chọn): HTP_TT_MODE = INBOX (mặc định, đẩy vào hộp thư nháp TikTok) | DIRECT (đăng thẳng, cần app đã audit)
 */

const HTP_TZ = 'Asia/Ho_Chi_Minh';
const HTP_GRAPH = 'https://graph.facebook.com/v21.0';
const HTP_TT_REDIRECT = 'https://store.htfitness.vn/tiktok-callback';
const HTP_PLATFORM_CODE = { TikTok: 'TT', Instagram: 'IG', Facebook: 'FB' };
const HTP_Q_HEAD = ['Queue ID', 'Content ID', 'Brand', 'Platform', 'Account', 'Video (Drive)', 'Caption',
  'Publish At (VN)', 'Status', 'Platform Ref', 'Post ID', 'Post URL', 'Error', 'Updated'];
const HTP_P = PropertiesService.getScriptProperties();

/* ================= setup & menu ================= */

function htpSetup() {
  const ss = SpreadsheetApp.getActive();
  htpSheet_('Publish Queue', HTP_Q_HEAD);
  htpSheet_('Performance', ['(chạy HT Publish → Cập nhật hiệu quả)']);
  ScriptApp.getProjectTriggers()
    .filter(t => /^htp/.test(t.getHandlerFunction()))
    .forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('htpOnOpen').forSpreadsheet(ss).onOpen().create();
  ScriptApp.newTrigger('htpProcessQueue').timeBased().everyMinutes(5).create();
  ScriptApp.newTrigger('htpBuildPerformance').timeBased().everyDays(1).atHour(7).create();
  DriveApp.getRootFolder(); // xin quyền Drive để đọc file video
  htpOnOpen();
}

function htpOnOpen() {
  SpreadsheetApp.getUi().createMenu('HT Publish')
    .addItem('Chốt video & lên lịch…', 'htpShowSidebar')
    .addItem('Chạy hàng đợi ngay', 'htpProcessQueue')
    .addItem('Cập nhật hiệu quả theo loại content', 'htpBuildPerformance')
    .addToUi();
}

function htpShowSidebar() {
  const html = HtmlService.createTemplateFromFile('HtpSidebar').evaluate().setTitle('Chốt video');
  SpreadsheetApp.getUi().showSidebar(html);
}

/* ================= sheet helpers ================= */

function htpSheet_(name, head) {
  const ss = SpreadsheetApp.getActive();
  let sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.getRange(1, 1, 1, head.length).setValues([head]).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  return sh;
}

/** Đọc tab theo tên cột → {sh, head, col(name)->index 0-based, rows} */
function htpTable_(name) {
  const sh = SpreadsheetApp.getActive().getSheetByName(name);
  if (!sh) throw new Error('Không thấy tab ' + name);
  const v = sh.getDataRange().getDisplayValues();
  const head = v[0].map(String);
  const idx = {};
  head.forEach((h, i) => { idx[h.trim()] = i; });
  return {
    sh: sh, head: head, rows: v.slice(1),
    col: n => { if (!(n in idx)) throw new Error(name + ': thiếu cột "' + n + '"'); return idx[n]; },
    has: n => n in idx
  };
}

function htpCfg_(key, def) {
  try {
    const t = htpTable_('Config');
    const r = t.rows.find(x => x[0] === key);
    return r && r[1] ? r[1] : def;
  } catch (e) { return def; }
}

function htpNow_() { return Utilities.formatDate(new Date(), HTP_TZ, 'yyyy-MM-dd HH:mm'); }
function htpParse_(s) { return Utilities.parseDate(String(s).trim(), HTP_TZ, 'yyyy-MM-dd HH:mm'); }

function htpLog_(contentId, field, oldV, newV, reason) {
  const sh = SpreadsheetApp.getActive().getSheetByName('Status Log');
  if (sh) sh.appendRow([htpNow_(), contentId, field, oldV || '', newV, 'htp-publish', reason || '']);
}

/** Ghi nhiều ô vào 1 dòng Master theo tên cột, kèm Status Log */
function htpSetMaster_(rowNo, contentId, changes, reason) {
  const t = htpTable_('Master');
  const cur = t.rows[rowNo - 2] || [];
  Object.keys(changes).forEach(k => {
    const c = t.col(k);
    const oldV = cur[c];
    if (String(oldV) === String(changes[k])) return;
    t.sh.getRange(rowNo, c + 1).setValue(changes[k]);
    htpLog_(contentId, k, oldV, changes[k], reason);
  });
  if (t.has('Last Updated')) t.sh.getRange(rowNo, t.col('Last Updated') + 1).setValue(htpNow_() + ' htp');
}

function htpDriveId_(s) {
  const m = String(s).match(/[-\w]{25,}/);
  if (!m) throw new Error('Link Drive không hợp lệ: ' + s);
  return m[0];
}

/* ================= dữ liệu cho sidebar ================= */

function htpSidebarData() {
  const t = htpTable_('Master');
  const groups = {};
  t.rows.forEach(r => {
    const g = r[t.col('Content Group ID')];
    if (!g) return;
    if (!groups[g]) groups[g] = {
      id: g, date: r[t.col('Date')], brand: r[t.col('Brand')], title: r[t.col('Content Title')],
      pillar: r[t.col('Content Pillar')], platforms: {}
    };
    groups[g].platforms[r[t.col('Platform')]] = {
      status: r[t.col('Publish Status')], caption: r[t.col('Caption / Copy')],
      time: r[t.col('Scheduled Publish Time')], account: r[t.col('Platform Account')]
    };
  });
  const list = Object.values(groups).filter(g => Object.values(g.platforms).some(p => !/Aired|Cancelled/i.test(p.status)));
  list.sort((a, b) => a.date < b.date ? -1 : 1);
  const accounts = HTP_P.getKeys().filter(k => /^HTP_(TT|META)_/.test(k))
    .map(k => k.replace(/^HTP_(TT|META)_/, '')).filter((v, i, a) => a.indexOf(v) === i);
  const pillars = [...new Set(t.rows.map(r => r[t.col('Content Pillar')]).filter(Boolean))];
  return { groups: list, accounts: accounts, pillars: pillars, today: htpNow_().slice(0, 10) };
}

/**
 * form = {group, brand, title, pillar, date, video, at:"yyyy-MM-dd HH:mm",
 *         targets:[{platform:"TikTok", account:"HPF", caption:"…"}]}
 */
function htpApprove(form) {
  if (!form.targets || !form.targets.length) throw new Error('Chưa chọn kênh nào');
  const at = htpParse_(form.at);
  if (isNaN(at)) throw new Error('Giờ đăng phải dạng yyyy-MM-dd HH:mm');
  const fileId = htpDriveId_(form.video);
  DriveApp.getFileById(fileId).getSize(); // kiểm tra đọc được
  const lock = LockService.getDocumentLock(); lock.waitLock(20000);
  try {
    const t = htpTable_('Master');
    let group = form.group;
    if (group && !form.brand) {
      const b = t.rows.find(r => r[t.col('Content Group ID')] === group);
      form.brand = b ? b[t.col('Brand')] : '';
    }
    if (!group) {
      const d = (form.date || form.at.slice(0, 10)).replace(/-/g, '');
      const pre = form.brand + '-' + d + '-';
      const n = t.rows.filter(r => String(r[t.col('Content Group ID')]).indexOf(pre) === 0)
        .map(r => +String(r[t.col('Content Group ID')]).slice(pre.length)).reduce((a, b) => Math.max(a, b), 0);
      group = pre + ('0' + (n + 1)).slice(-2);
    }
    const q = htpSheet_('Publish Queue', HTP_Q_HEAD);
    const out = [];
    form.targets.forEach(tg => {
      const code = HTP_PLATFORM_CODE[tg.platform];
      if (!code) throw new Error('Platform chưa hỗ trợ: ' + tg.platform);
      const cid = group + '-' + code;
      let i = t.rows.findIndex(r => r[t.col('Content ID')] === cid);
      if (i < 0) {
        const row = t.head.map(() => '');
        const set = (k, v) => { if (t.has(k)) row[t.col(k)] = v; };
        const base = t.rows.find(r => r[t.col('Content Group ID')] === group);
        if (base) base.forEach((v, j) => { row[j] = v; });
        set('Content ID', cid); set('Platform', tg.platform); set('Content Group ID', group);
        set('Date', form.at.slice(0, 10)); set('Brand', form.brand || (base && base[t.col('Brand')]));
        if (!base) { set('Content Title', form.title || ''); set('Content Pillar', form.pillar || ''); set('Content Format', 'Video 9:16'); }
        ['Actual Publish Time', 'Published Post URL', 'Post ID', 'Flags', 'Delay Reason', 'Verification Method'].forEach(k => set(k, ''));
        set('Publish Status', 'Scheduled'); set('Sync State', 'Active'); set('Last Updated', htpNow_() + ' htp');
        t.sh.appendRow(row);
        htpLog_(cid, '(new record)', '', 'tạo từ HT Publish', 'chốt video');
        t.rows.push(row);
        i = t.rows.length - 1;
      }
      htpSetMaster_(i + 2, cid, {
        'Source Material Link': 'https://drive.google.com/file/d/' + fileId + '/view',
        'Caption / Copy': tg.caption,
        'Scheduled Publish Time': form.at,
        'Platform Account': tg.account,
        'Production Status': 'Done',
        'Approval Status': 'Approved',
        'Publish Status': 'Scheduled'
      }, 'chốt video');
      if (form.template && t.has('Manual Notes')) {
        const mn = String(t.rows[i][t.col('Manual Notes')] || '').replace(/(^|; )Template: [^;]*/g, '').replace(/^; /, '');
        htpSetMaster_(i + 2, cid, { 'Manual Notes': (mn ? mn + '; ' : '') + 'Template: ' + form.template }, 'chốt video');
      }
      const qid = 'Q' + Date.now().toString(36) + code;
      q.appendRow([qid, cid, form.brand || '', tg.platform, tg.account, fileId, tg.caption, form.at, 'Queued', '', '', '', '', htpNow_()]);
      out.push(cid);
    });
    return { group: group, contentIds: out };
  } finally { lock.releaseLock(); }
}

/* ================= hàng đợi ================= */

/**
 * Phiếu chốt gửi từ artifact "Pantone outfit video" (Drive connector tạo file htp-ticket-*.json).
 * Mỗi phiếu = 1 lần htpApprove; xong đổi tên thành htp-done-… (lỗi: htp-error-…).
 */
function htpPollTickets() {
  const it = DriveApp.searchFiles("title contains 'htp-ticket-' and trashed = false");
  let n = 0;
  while (it.hasNext() && n < 10) {
    const f = it.next(); n++;
    const name = f.getName();
    if (name.indexOf('htp-ticket-') !== 0) continue;
    try {
      const form = JSON.parse(f.getBlob().getDataAsString());
      const r = htpApprove(form);
      f.setName(name.replace('htp-ticket-', 'htp-done-'));
      f.setDescription('Đã chốt ' + r.group + ': ' + r.contentIds.join(', ') + ' lúc ' + htpNow_());
    } catch (e) {
      f.setName(name.replace('htp-ticket-', 'htp-error-'));
      f.setDescription(String(e.message || e).slice(0, 500));
      htpLog_('(ticket)', 'TicketError', name, String(e.message || e).slice(0, 200), 'htpPollTickets');
    }
  }
}

function htpProcessQueue() {
  try { htpPollTickets(); } catch (e) { Logger.log('tickets: ' + e); }
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(5000)) return;
  const started = Date.now();
  try {
    const t = htpTable_('Publish Queue');
    const C = n => t.col(n);
    for (let i = 0; i < t.rows.length; i++) {
      if (Date.now() - started > 4 * 60 * 1000) break; // chừa thời gian, lượt sau làm tiếp
      const r = t.rows[i];
      const st = r[C('Status')];
      if (!/^(Queued|Uploaded|FB Scheduled|Inbox)$/.test(st)) continue;
      const job = {
        row: i + 2, cid: r[C('Content ID')], platform: r[C('Platform')], acc: String(r[C('Account')]).toUpperCase(),
        file: r[C('Video (Drive)')], caption: r[C('Caption')], at: htpParse_(r[C('Publish At (VN)')]),
        status: st, ref: r[C('Platform Ref')]
      };
      const put = (o) => Object.keys(o).forEach(k => t.sh.getRange(job.row, C(k) + 1).setValue(o[k]));
      try {
        const res = ({ TikTok: htpRunTikTok_, Instagram: htpRunInstagram_, Facebook: htpRunFacebook_ })[job.platform](job);
        if (!res) continue;
        res.Updated = htpNow_(); res.Error = '';
        put(res);
        if (res.Status === 'Published') htpMarkAired_(job.cid, res['Post ID'], res['Post URL']);
      } catch (e) {
        put({ Status: 'Error', Error: String(e.message || e).slice(0, 400), Updated: htpNow_() });
        htpLog_(job.cid, 'PublishError', '', String(e.message || e).slice(0, 200), 'htpProcessQueue');
      }
    }
  } finally { lock.releaseLock(); }
}

function htpMarkAired_(cid, postId, url) {
  const t = htpTable_('Master');
  const i = t.rows.findIndex(r => r[t.col('Content ID')] === cid);
  if (i < 0) return;
  const ch = { 'Publish Status': 'Aired', 'Actual Publish Time': htpNow_(), 'Published Post URL': url || '' };
  if (t.has('Post ID')) ch['Post ID'] = postId ? "'" + postId : '';
  if (t.has('Verification Method')) ch['Verification Method'] = 'API (publish)';
  htpSetMaster_(i + 2, cid, ch, 'đăng bởi HT Publish');
}

/* ---------- Drive: đọc từng khúc file (không giới hạn 50MB) ---------- */

function htpDriveSize_(id) { return DriveApp.getFileById(id).getSize(); }
function htpDriveChunk_(id, start, end) {
  const r = UrlFetchApp.fetch('https://www.googleapis.com/drive/v3/files/' + id + '?alt=media&supportsAllDrives=true', {
    headers: { Authorization: 'Bearer ' + ScriptApp.getOAuthToken(), Range: 'bytes=' + start + '-' + end },
    muteHttpExceptions: true
  });
  if (r.getResponseCode() >= 300) throw new Error('Drive ' + r.getResponseCode() + ': ' + r.getContentText().slice(0, 200));
  return r.getContent();
}

/* ---------- Meta (Facebook Reels + Instagram Reels) ---------- */

function htpMeta_(acc) {
  const s = HTP_P.getProperty('HTP_META_' + acc);
  if (!s) throw new Error('Thiếu Script Property HTP_META_' + acc);
  return JSON.parse(s);
}
function htpGraph_(method, path, params) {
  const r = UrlFetchApp.fetch(path.indexOf('http') === 0 ? path : HTP_GRAPH + path, {
    method: method, payload: method === 'post' ? params : undefined, muteHttpExceptions: true
  });
  const j = JSON.parse(r.getContentText() || '{}');
  if (j.error) throw new Error('Meta: ' + (j.error.error_user_msg || j.error.message));
  return j;
}
function htpGraphGet_(path, q) {
  return htpGraph_('get', HTP_GRAPH + path + '?' + Object.keys(q).map(k => k + '=' + encodeURIComponent(q[k])).join('&'));
}
/** Upload resumable kiểu rupload.facebook.com theo khúc 20MB */
function htpRupload_(url, token, fileId) {
  const size = htpDriveSize_(fileId), CH = 20 * 1024 * 1024;
  for (let off = 0; off < size; off += CH) {
    const end = Math.min(off + CH, size) - 1;
    const r = UrlFetchApp.fetch(url, {
      method: 'post', muteHttpExceptions: true, contentType: 'application/octet-stream',
      headers: { Authorization: 'OAuth ' + token, offset: String(off), file_size: String(size) },
      payload: htpDriveChunk_(fileId, off, end)
    });
    if (r.getResponseCode() >= 300) throw new Error('Upload ' + r.getResponseCode() + ': ' + r.getContentText().slice(0, 300));
  }
}

function htpRunFacebook_(job) {
  const m = htpMeta_(job.acc);
  const now = Date.now(), at = job.at.getTime();
  if (job.status === 'Queued') {
    const lead = at - now;
    if (lead < 12 * 60 * 1000 && lead > 0) return null; // quá sát giờ để hẹn → đợi đúng giờ rồi đăng thẳng
    const start = htpGraph_('post', '/' + m.page_id + '/video_reels', { upload_phase: 'start', access_token: m.page_token });
    htpRupload_(start.upload_url || ('https://rupload.facebook.com/video-upload/v21.0/' + start.video_id), m.page_token, job.file);
    const fin = { upload_phase: 'finish', video_id: start.video_id, description: job.caption, access_token: m.page_token };
    if (lead >= 12 * 60 * 1000) { fin.video_state = 'SCHEDULED'; fin.scheduled_publish_time = String(Math.floor(at / 1000)); }
    else fin.video_state = 'PUBLISHED';
    htpGraph_('post', '/' + m.page_id + '/video_reels', fin);
    return { Status: fin.video_state === 'SCHEDULED' ? 'FB Scheduled' : 'Uploaded', 'Platform Ref': start.video_id };
  }
  if (now < at) return null;
  const v = htpGraphGet_('/' + job.ref, { fields: 'permalink_url,status', access_token: m.page_token });
  const ok = v.status && v.status.video_status === 'ready' && (!v.status.publishing_phase || v.status.publishing_phase.status === 'complete');
  if (!ok) return null;
  const url = v.permalink_url ? (v.permalink_url.indexOf('http') === 0 ? v.permalink_url : 'https://www.facebook.com' + v.permalink_url) : '';
  return { Status: 'Published', 'Post ID': "'" + job.ref, 'Post URL': url };
}

function htpRunInstagram_(job) {
  const m = htpMeta_(job.acc);
  if (!m.ig_user_id) throw new Error('HTP_META_' + job.acc + ' thiếu ig_user_id');
  const now = Date.now(), at = job.at.getTime();
  if (job.status === 'Queued') {
    if (at - now > 2 * 3600 * 1000) return null; // container sống 24h → chỉ upload trong 2h trước giờ đăng
    const c = htpGraph_('post', '/' + m.ig_user_id + '/media', {
      media_type: 'REELS', upload_type: 'resumable', caption: job.caption, share_to_feed: 'true', access_token: m.page_token
    });
    htpRupload_(c.uri || ('https://rupload.facebook.com/ig-api-upload/v21.0/' + c.id), m.page_token, job.file);
    return { Status: 'Uploaded', 'Platform Ref': c.id };
  }
  if (now < at) return null;
  const s = htpGraphGet_('/' + job.ref, { fields: 'status_code,status', access_token: m.page_token });
  if (s.status_code === 'ERROR' || s.status_code === 'EXPIRED') throw new Error('IG container ' + s.status_code + ' ' + (s.status || ''));
  if (s.status_code !== 'FINISHED') return null;
  const p = htpGraph_('post', '/' + m.ig_user_id + '/media_publish', { creation_id: job.ref, access_token: m.page_token });
  const info = htpGraphGet_('/' + p.id, { fields: 'permalink', access_token: m.page_token });
  return { Status: 'Published', 'Post ID': "'" + p.id, 'Post URL': info.permalink || '' };
}

/* ---------- TikTok Content Posting API ---------- */

function htpTikTokAuthUrl(acc) {
  acc = String(acc).toUpperCase();
  const url = 'https://www.tiktok.com/v2/auth/authorize/?client_key=' + HTP_P.getProperty('TT_CLIENT_KEY') +
    '&scope=user.info.basic,video.list,video.upload,video.publish&response_type=code&redirect_uri=' +
    encodeURIComponent(HTP_TT_REDIRECT) + '&state=' + acc;
  Logger.log(url);
  return url;
}
/** Dán NGUYÊN URL callback (có ?code=…&state=ACC) vào đây */
function htpTikTokSaveCode(callbackUrl) {
  const code = decodeURIComponent((callbackUrl.match(/code=([^&\s]+)/) || [])[1] || '');
  const acc = ((callbackUrl.match(/state=([A-Za-z]+)/) || [])[1] || '').toUpperCase();
  if (!code || !acc) throw new Error('URL thiếu code hoặc state');
  htpTtSave_(acc, htpTtToken_({ code: code, grant_type: 'authorization_code', redirect_uri: HTP_TT_REDIRECT }));
  Logger.log('Đã lưu token TikTok cho ' + acc);
}
function htpTtToken_(p) {
  p.client_key = HTP_P.getProperty('TT_CLIENT_KEY'); p.client_secret = HTP_P.getProperty('TT_CLIENT_SECRET');
  const r = UrlFetchApp.fetch('https://open.tiktokapis.com/v2/oauth/token/', {
    method: 'post', payload: p, muteHttpExceptions: true, contentType: 'application/x-www-form-urlencoded'
  });
  const j = JSON.parse(r.getContentText());
  if (!j.access_token) throw new Error('TikTok token: ' + (j.error_description || j.error || r.getContentText()));
  return j;
}
function htpTtSave_(acc, j) {
  const now = Date.now();
  HTP_P.setProperty('HTP_TT_' + acc, JSON.stringify({
    access: j.access_token, refresh: j.refresh_token, open_id: j.open_id,
    access_exp: now + j.expires_in * 1000, refresh_exp: now + j.refresh_expires_in * 1000
  }));
}
function htpTtAccess_(acc) {
  const s = HTP_P.getProperty('HTP_TT_' + acc);
  if (!s) throw new Error('TikTok ' + acc + ' chưa ủy quyền (chạy htpTikTokAuthUrl("' + acc + '"))');
  let tk = JSON.parse(s);
  if (Date.now() > tk.access_exp - 10 * 60 * 1000) {
    htpTtSave_(acc, htpTtToken_({ grant_type: 'refresh_token', refresh_token: tk.refresh }));
    tk = JSON.parse(HTP_P.getProperty('HTP_TT_' + acc));
  }
  return tk.access;
}
function htpTt_(acc, path, body) {
  const r = UrlFetchApp.fetch('https://open.tiktokapis.com' + path, {
    method: 'post', contentType: 'application/json; charset=UTF-8', muteHttpExceptions: true,
    headers: { Authorization: 'Bearer ' + htpTtAccess_(acc) }, payload: JSON.stringify(body || {})
  });
  const j = JSON.parse(r.getContentText());
  if (j.error && j.error.code !== 'ok') throw new Error('TikTok: ' + j.error.code + ' ' + j.error.message);
  return j.data;
}

function htpRunTikTok_(job) {
  const now = Date.now(), at = job.at.getTime();
  const direct = String(htpCfg_('HTP_TT_MODE', 'INBOX')).toUpperCase() === 'DIRECT';
  if (job.status === 'Queued') {
    if (now < at - 3 * 60 * 1000) return null; // TikTok không có hẹn giờ qua API → đẩy lên đúng giờ
    const size = htpDriveSize_(job.file), CH = 20 * 1024 * 1024;
    const count = size <= CH ? 1 : Math.floor(size / CH);
    const chunk = count === 1 ? size : CH;
    const source = { source: 'FILE_UPLOAD', video_size: size, chunk_size: chunk, total_chunk_count: count };
    let init;
    if (direct) {
      const ci = htpTt_(job.acc, '/v2/post/publish/creator_info/query/');
      const opts = ci.privacy_level_options || [];
      init = htpTt_(job.acc, '/v2/post/publish/video/init/', {
        post_info: {
          title: job.caption.slice(0, 2200),
          privacy_level: opts.indexOf('PUBLIC_TO_EVERYONE') >= 0 ? 'PUBLIC_TO_EVERYONE' : opts[0],
          disable_comment: false, disable_duet: false, disable_stitch: false
        },
        source_info: source
      });
    } else {
      init = htpTt_(job.acc, '/v2/post/publish/inbox/video/init/', { source_info: source });
    }
    for (let k = 0; k < count; k++) {
      const s = k * chunk, e = (k === count - 1 ? size : s + chunk) - 1;
      const r = UrlFetchApp.fetch(init.upload_url, {
        method: 'put', contentType: 'video/mp4', muteHttpExceptions: true,
        headers: { 'Content-Range': 'bytes ' + s + '-' + e + '/' + size },
        payload: htpDriveChunk_(job.file, s, e)
      });
      if (r.getResponseCode() >= 300) throw new Error('TikTok upload ' + r.getResponseCode() + ': ' + r.getContentText().slice(0, 200));
    }
    return { Status: 'Uploaded', 'Platform Ref': init.publish_id };
  }
  const st = htpTt_(job.acc, '/v2/post/publish/status/fetch/', { publish_id: job.ref });
  if (st.status === 'FAILED') throw new Error('TikTok publish FAILED: ' + (st.fail_reason || ''));
  if (st.status === 'SEND_TO_USER_INBOX') return job.status === 'Inbox' ? null : { Status: 'Inbox' };
  if (st.status !== 'PUBLISH_COMPLETE') return null;
  const ids = st.publicaly_available_post_id || st.publicly_available_post_id || [];
  if (!ids.length) return job.status === 'Inbox' ? null : { Status: 'Inbox' };
  return { Status: 'Published', 'Post ID': "'" + ids[0], 'Post URL': 'https://www.tiktok.com/video/' + ids[0] };
}

/* ================= hiệu quả theo loại content ================= */

function htpNum_(s) {
  s = String(s || '').replace(/%/g, '').trim();
  if (!s) return NaN;
  if (/,\d+$/.test(s)) s = s.replace(/\./g, '').replace(',', '.'); // 1.234,5
  else s = s.replace(/[.,](?=\d{3}\b)/g, '');                      // 1.234 / 1,234
  return Number(s);
}
function htpMedian_(a) {
  if (!a.length) return '';
  const b = a.slice().sort((x, y) => x - y), h = b.length >> 1;
  return b.length % 2 ? b[h] : (b[h - 1] + b[h]) / 2;
}

/**
 * Lấy snapshot mới nhất của mỗi Content ID ở mốc 72h (thiếu thì 168h → 24h) trong tab Metrics,
 * ghép với Master (Pillar, Format, Brand, Platform, Account) → tab Performance.
 */
function htpBuildPerformance() {
  const M = htpTable_('Master'), X = htpTable_('Metrics');
  const meta = {};
  M.rows.forEach(r => {
    meta[r[M.col('Content ID')]] = {
      brand: r[M.col('Brand')], platform: r[M.col('Platform')], pillar: r[M.col('Content Pillar')] || '(chưa gắn)',
      format: r[M.col('Content Format')] || '', account: M.has('Platform Account') ? r[M.col('Platform Account')] : '',
      title: r[M.col('Content Title')]
    };
  });
  const rank = { '72h': 3, '168h': 2, '24h': 1 };
  const best = {};
  X.rows.forEach(r => {
    const cid = r[X.col('Content ID')], ms = r[X.col('Milestone')];
    if (!meta[cid] || !rank[ms] || r[X.col('Error')]) return;
    const cur = best[cid];
    const better = !cur || rank[ms] > rank[cur.ms] || (rank[ms] === rank[cur.ms] && r[X.col('Snapshot Time')] > cur.t);
    if (better) best[cid] = {
      ms: ms, t: r[X.col('Snapshot Time')], views: htpNum_(r[X.col('Views')]), likes: htpNum_(r[X.col('Likes')]) || 0,
      comments: htpNum_(r[X.col('Comments')]) || 0, shares: htpNum_(r[X.col('Shares')]) || 0,
      saves: htpNum_(r[X.col('Saves')]) || 0
    };
  });
  const agg = {};
  Object.keys(best).forEach(cid => {
    const m = meta[cid], b = best[cid];
    if (!(b.views > 0)) return;
    const key = [m.pillar, m.platform, m.brand].join('|');
    const a = agg[key] = agg[key] || { pillar: m.pillar, platform: m.platform, brand: m.brand, views: [], er: [], top: null };
    const er = (b.likes + 2 * b.comments + 4 * b.shares + 2 * b.saves) / b.views;
    a.views.push(b.views); a.er.push(er);
    if (!a.top || b.views > a.top.views) a.top = { views: b.views, title: m.title, cid: cid };
  });
  const rows = Object.values(agg).map(a => [
    a.pillar, a.platform, a.brand, a.views.length, htpMedian_(a.views),
    Math.round(a.views.reduce((x, y) => x + y, 0) / a.views.length),
    a.er.reduce((x, y) => x + y, 0) / a.er.length,
    a.top.cid + ' — ' + String(a.top.title).slice(0, 60) + ' (' + a.top.views + ')'
  ]).sort((x, y) => (y[4] || 0) - (x[4] || 0));
  const sh = htpSheet_('Performance', ['x']);
  sh.clear();
  sh.getRange(1, 1).setValue('Hiệu quả theo loại content (mốc 72h, thiếu thì 168h/24h) — cập nhật ' + htpNow_()).setFontWeight('bold');
  const head = ['Content Pillar', 'Platform', 'Brand', 'Số bài', 'Views trung vị', 'Views TB', 'Engagement TB (thích+2BL+4CS+2Lưu)/xem', 'Bài tốt nhất'];
  sh.getRange(3, 1, 1, head.length).setValues([head]).setFontWeight('bold').setBackground('#0E0E10').setFontColor('#FFFFFF');
  if (rows.length) {
    sh.getRange(4, 1, rows.length, head.length).setValues(rows);
    sh.getRange(4, 7, rows.length, 1).setNumberFormat('0.00%');
    sh.getRange(4, 5, rows.length, 2).setNumberFormat('#,##0');
  }
  sh.setFrozenRows(3);
  sh.autoResizeColumns(1, 7);
  return rows.length;
}
