/* HTA fashion cut: shot detection, framing classification, outfit grouping, beat grid, auto timeline, QC, 1080x1920 export.
   Template only: no footage or music is stored; structures are in beats so they follow any song. */
(() => {
const S = window.__studio;
if (!S) return;
const $ = id => document.getElementById(id);
const esc = S.esc, cv = S.cv;
const W = 1080, H = 1920;
const TYPES = {close: 'Cận mặt', medium: 'Trung', full: 'Toàn thân', detail: 'Detail'};
const FALLBACK = {close: ['close', 'medium', 'detail'], medium: ['medium', 'close', 'full'], full: ['full', 'medium'], detail: ['detail', 'close', 'medium']};
const OUTFITS = 'ABCDEF'.split('');
/* Structure presets in beats. hold = viewer pause on product; move = cut as the model starts moving; jump = same take, new pose. */
const PRESETS = {
  ref: [
    ['close', 1.5, 'move', 'Hook: mặt, tóc, vai', 0], ['full', 1, 'move', 'Toàn thân, cắt thẳng', 0], ['medium', 1, 'move', 'Pose tay chạm áo', 0],
    ['detail', 2, 'hold', 'Giữ detail: vải, tay áo, đường may', 0], ['medium', 1, 'move', 'Nghiêng người / profile', 0], ['full', 1, 'move', 'Toàn thân', 0],
    ['full', 1, 'jump', 'Jump cut đổi pose', 0], ['medium', 1, 'move', 'Đổi outfit, cắt thẳng', 1], ['full', 1.5, 'hold', 'Giữ toàn thân: form dáng', 1],
    ['medium', 1, 'move', 'Pose tay / tóc', 1], ['detail', 1.25, 'hold', 'Detail: cạp, khoá, chất liệu', 1], ['medium', 1, 'move', 'Xoay 3/4', 1],
    ['medium', 1, 'jump', 'Jump cut', 1], ['full', 1, 'move', 'Toàn thân bước', 1], ['close', 1, 'move', 'Quay lại outfit đầu', 0], ['close', 1.5, 'hold', 'Pose kết, nhìn camera', 0]
  ],
  one: [
    ['close', 1.5, 'move', 'Hook: mặt, tóc', 0], ['full', 1.5, 'hold', 'Giữ toàn thân', 0], ['detail', 1.5, 'hold', 'Detail chất liệu', 0],
    ['medium', 1, 'move', 'Pose tay', 0], ['full', 1, 'move', 'Toàn thân xoay', 0], ['full', 1, 'jump', 'Jump cut đổi pose', 0],
    ['detail', 1.25, 'hold', 'Detail cạp / đường may', 0], ['medium', 1, 'move', 'Nghiêng 3/4', 0], ['medium', 1, 'jump', 'Jump cut', 0],
    ['full', 1.25, 'hold', 'Toàn thân bước', 0], ['close', 1.5, 'hold', 'Pose kết', 0]
  ]
};
const st = (() => { try { return JSON.parse(localStorage.getItem('htFashion') || 'null') || {}; } catch (e) { return {}; } })();
const persist = () => { try { localStorage.setItem('htFashion', JSON.stringify({preset: state.preset, learned: state.learned, bpm: state.bpmManual, len: state.len, qual: $('fxQual').value})); } catch (e) {} };

const state = {
  active: false, sources: [], shots: [], items: [], sel: -1,
  preset: st.preset || 'ref', learned: st.learned || null, bpmManual: st.bpm || 100, len: st.len || 0,
  music: null, playing: false, t: 0, t0: 0, rec: null, scanning: false
};
$('fxBpm').value = state.bpmManual; $('fxLen').value = String(state.len); $('fxPreset').value = state.preset; if (st.qual) $('fxQual').value = st.qual;

/* ---------- helpers ---------- */
const fmtS = t => { t = Math.max(0, t || 0); const m = Math.floor(t / 60), s = t - m * 60; return m + ':' + (s < 10 ? '0' : '') + s.toFixed(1); };
const fmt2 = t => (Math.round(t * 100) / 100).toFixed(2) + 's';
const mkVideo = url => { const v = document.createElement('video'); v.src = url; v.muted = true; v.playsInline = true; v.preload = 'auto'; v.crossOrigin = 'anonymous'; return v; };
const once = (el, ev, ms) => new Promise(res => { let done = false; const f = () => { if (done) return; done = true; el.removeEventListener(ev, f); res(true); }; el.addEventListener(ev, f); setTimeout(() => { if (!done) { done = true; el.removeEventListener(ev, f); res(false); } }, ms || 4000); });
async function loaded(v){ if (v.readyState >= 1) return true; return once(v, 'loadedmetadata', 15000); }
async function seek(v, t){ if (Math.abs(v.currentTime - t) < 0.001 && v.readyState >= 2) return true; v.currentTime = t; return once(v, 'seeked', 4000); }
function coverDraw(c, v, w, h){ const vw = v.videoWidth, vh = v.videoHeight; if (!vw) return; const s = Math.max(w / vw, h / vh); c.drawImage(v, (w - vw * s) / 2, (h - vh * s) / 2, vw * s, vh * s); }
const beatLen = () => 60 / (state.music ? state.music.bpm : (+$('fxBpm').value || 100));

/* ---------- footage scan ---------- */
const TW = 48, TH = 86;
const tiny = document.createElement('canvas'); tiny.width = TW; tiny.height = TH; const tctx = tiny.getContext('2d', {willReadFrequently: true});
const segC = document.createElement('canvas'); segC.width = 288; segC.height = 512; const segCtx = segC.getContext('2d', {willReadFrequently: true});
const thC = document.createElement('canvas'); thC.width = 120; thC.height = 213; const thCtx = thC.getContext('2d');

$('fxIn').onchange = e => { addSources(e.target.files); e.target.value = ''; };
$('fxRescan').onclick = () => scanAll(true);
function addSources(files){
  [...files].filter(f => f.type.startsWith('video/')).forEach(f => state.sources.push({id: 's' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), name: f.name, url: URL.createObjectURL(f), dur: 0, outfit: 'auto', scanned: false}));
  renderSources(); scanAll(false);
}
function renderSources(){
  const ul = $('fxSrcs'); ul.innerHTML = '';
  state.sources.forEach((s, i) => {
    const li = document.createElement('li');
    const nm = document.createElement('span'); nm.className = 'nm'; nm.textContent = (i + 1) + '. ' + s.name;
    const d = document.createElement('span'); d.className = 'd'; d.textContent = s.scanned ? s.nShots + ' cảnh · ' + S.fmt(s.dur) : (s.dur ? S.fmt(s.dur) : '…');
    const sel = document.createElement('select'); sel.setAttribute('aria-label', 'Outfit của ' + s.name); sel.style.width = 'auto';
    sel.innerHTML = '<option value="auto">Outfit: tự nhận</option>' + OUTFITS.slice(0, 4).map(o => '<option value="' + o + '">Outfit ' + o + '</option>').join('');
    sel.value = s.outfit; sel.onchange = () => { s.outfit = sel.value; assignOutfits(); renderShots(); autoBuild(); };
    const x = document.createElement('button'); x.textContent = 'Xoá';
    x.onclick = () => { stop(); state.sources.splice(i, 1); state.shots = state.shots.filter(sh => sh.src !== s.id); URL.revokeObjectURL(s.url); renderSources(); renderShots(); autoBuild(); };
    li.append(nm, d, sel, x); ul.append(li);
  });
  $('fxRescan').hidden = !state.sources.length;
}
async function scanAll(force){
  if (state.scanning) return; state.scanning = true;
  try {
    const todo = state.sources.filter(s => force || !s.scanned);
    if (force) state.shots = state.shots.filter(sh => !todo.some(s => s.id === sh.src));
    for (let k = 0; k < todo.length; k++) {
      const s = todo[k];
      if (!state.sources.includes(s)) continue;
      const shots = await scanSource(s, (p, msg) => { $('fxProg').style.width = ((k + p) / todo.length * 100).toFixed(1) + '%'; $('fxScan').textContent = 'Đang phân tích ' + s.name + ': ' + msg; });
      if (!state.sources.includes(s)) continue;
      state.shots = state.shots.filter(sh => sh.src !== s.id).concat(shots);
      s.scanned = true; s.nShots = shots.length; renderSources();
    }
    assignOutfits(); renderShots();
    const n = state.shots.length;
    $('fxScan').textContent = n ? n + ' cảnh từ ' + state.sources.length + ' footage · ' + Object.keys(TYPES).map(t => state.shots.filter(x => x.type === t).length + ' ' + TYPES[t].toLowerCase()).join(', ') : '';
    $('fxProg').style.width = n ? '100%' : '0%';
    autoBuild();
  } catch (e) { $('fxScan').textContent = 'Không phân tích được footage: ' + (e && e.message || e); }
  state.scanning = false;
}
/** Sample frames → frame-difference series → cuts → shots; classify each shot from a segmentation of its middle frame. */
async function scanSource(s, prog){
  const v = mkVideo(s.url);
  if (!await loaded(v) || !v.duration) throw new Error('trình duyệt không mở được ' + s.name + ' (thử MP4 H.264)');
  s.dur = v.duration; s.w = v.videoWidth; s.h = v.videoHeight;
  const fps = s.dur < 40 ? 8 : s.dur < 120 ? 5 : 3, n = Math.floor(s.dur * fps);
  const series = []; let prev = null;
  for (let i = 0; i <= n; i++) {
    const t = Math.min(s.dur - 0.05, i / fps);
    await seek(v, t);
    tctx.drawImage(v, 0, 0, TW, TH);
    const px = tctx.getImageData(0, 0, TW, TH).data, g = new Float32Array(TW * TH);
    for (let j = 0; j < g.length; j++) g[j] = px[j * 4] * .3 + px[j * 4 + 1] * .59 + px[j * 4 + 2] * .11;
    let d = 0; if (prev) { for (let j = 0; j < g.length; j++) d += Math.abs(g[j] - prev[j]); d /= g.length; }
    series.push({t, d}); prev = g;
    if (i % 8 === 0) prog(i / n * .7, 'tìm điểm cắt ' + Math.round(i / n * 100) + '%');
  }
  // cuts: local peaks well above the local median
  const cuts = [0];
  for (let i = 1; i < series.length - 1; i++) {
    const win = series.slice(Math.max(1, i - 12), i + 13).map(x => x.d).sort((a, b) => a - b), med = win[win.length >> 1] || 0;
    const d = series[i].d;
    if (d > Math.max(13, med * 3.2) && d >= series[i - 1].d && d >= series[i + 1].d && series[i].t - cuts[cuts.length - 1] > 0.4) cuts.push(series[i].t - 0.5 / fps);
  }
  cuts.push(s.dur);
  const motion = series.map((x, i) => ({t: x.t, m: cuts.some(c => Math.abs(c - x.t) < 1 / fps) ? 0 : x.d}));
  const shots = [];
  for (let k = 0; k < cuts.length - 1; k++) {
    const a = cuts[k] + 0.04, b = cuts[k + 1] - 0.04;
    if (b - a < 0.35) continue;
    const mid = (a + b) / 2;
    await seek(v, mid);
    thCtx.fillStyle = '#222'; thCtx.fillRect(0, 0, 120, 213); coverDraw(thCtx, v, 120, 213);
    const thumb = thC.toDataURL('image/jpeg', .7);
    segCtx.fillStyle = '#000'; segCtx.fillRect(0, 0, 288, 512); coverDraw(segCtx, v, 288, 512);
    const f = await features();
    shots.push({id: s.id + '_' + k, src: s.id, a, b, mid, thumb, type: f ? f.type : 'medium', auto: f ? f.type : 'medium', feat: f, color: f ? f.color : null,
      outfit: 'A', outfitAuto: 'A', star: false, off: false, motion: motion.filter(x => x.t >= a && x.t <= b)});
    prog(.7 + .3 * (k + 1) / (cuts.length - 1), 'phân loại cảnh ' + (k + 1) + '/' + (cuts.length - 1));
  }
  v.removeAttribute('src'); v.load();
  return shots;
}
/** Framing from the multiclass selfie mask: 0 bg, 1 hair, 2 body skin, 3 face skin, 4 clothes, 5 other. */
async function features(){
  const r = await S.segment(segC);
  if (!r) return null;
  const {w, h, m} = r, N = w * h;
  let P = 0, F = 0, Sk = 0, Hr = 0, C = 0, top = h;
  const rowP = new Float32Array(h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const i = y * w + x; if (m[0][i] < .5) { P++; rowP[y]++; }
    if (m[3] && m[3][i] > .5) F++; if (m[2] && m[2][i] > .5) Sk++; if (m[1] && m[1][i] > .5) Hr++; if (m[4] && m[4][i] > .5) C++;
  }
  for (let y = 0; y < h; y++) if (rowP[y] / w > .02) { top = y; break; }
  P /= N; F /= N; Sk /= N; Hr /= N; C /= N; const tp = top / h;
  // clothes colour (upper / lower halves of the person) for outfit grouping
  const px = segCtx.getImageData(0, 0, 288, 512).data, sx = 288 / w, sy = 512 / h;
  const acc = [[0, 0, 0, 0], [0, 0, 0, 0]], midY = (top + h) / 2;
  for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 2) {
    const i = y * w + x; if (!m[4] || m[4][i] < .5) continue;
    const j = (Math.min(511, Math.round(y * sy)) * 288 + Math.min(287, Math.round(x * sx))) * 4, k = y < midY ? 0 : 1;
    acc[k][0] += px[j]; acc[k][1] += px[j + 1]; acc[k][2] += px[j + 2]; acc[k][3]++;
  }
  const color = acc.map(a => a[3] ? [a[0] / a[3], a[1] / a[3], a[2] / a[3]] : null);
  let type = 'medium';
  if (P < .03 || (F < .004 && P > .2) || Sk > .1) type = 'detail';
  else if (P < .27 && tp > .2) type = 'full';
  else if ((F >= .036 && C < .27) || (Hr > .09 && F > .025)) type = 'close';
  return {type, P, F, Sk, Hr, C, top: tp, color};
}
function assignOutfits(){
  const clusters = [];
  const dist = (a, b) => { let d = 0, n = 0; for (let k = 0; k < 2; k++) if (a[k] && b[k]) { d += Math.hypot(a[k][0] - b[k][0], a[k][1] - b[k][1], a[k][2] - b[k][2]); n++; } return n ? d / n : 1e9; };
  state.sources.forEach(s => state.shots.filter(sh => sh.src === s.id).sort((x, y) => x.a - y.a).forEach(sh => {
    if (s.outfit !== 'auto') { sh.outfitAuto = s.outfit; return; }
    if (!sh.color || (!sh.color[0] && !sh.color[1]) || sh.type === 'detail') { sh.outfitAuto = null; return; }
    let best = -1, bd = 1e9; clusters.forEach((c, i) => { const d = dist(sh.color, c.c); if (d < bd) { bd = d; best = i; } });
    if (best < 0 || bd > 48) { if (clusters.length < OUTFITS.length) { clusters.push({c: sh.color.map(x => x && x.slice()), n: 1}); best = clusters.length - 1; } }
    else { const c = clusters[best]; c.n++; for (let k = 0; k < 2; k++) if (sh.color[k] && c.c[k]) for (let j = 0; j < 3; j++) c.c[k][j] += (sh.color[k][j] - c.c[k][j]) / c.n; }
    sh.outfitAuto = OUTFITS[best];
  }));
  // detail shots / unknown colour take the outfit of the nearest shot in the same source
  state.shots.forEach(sh => {
    if (sh.outfitAuto) return;
    const near = state.shots.filter(x => x.src === sh.src && x.outfitAuto).sort((x, y) => Math.abs(x.mid - sh.mid) - Math.abs(y.mid - sh.mid))[0];
    sh.outfitAuto = near ? near.outfitAuto : 'A';
  });
  state.shots.forEach(sh => { if (!sh.outfitManual) sh.outfit = sh.outfitAuto; });
}
function renderShots(){
  const box = $('fxShots'), f = $('fxFilter').value;
  const list = state.shots.filter(s => !f || s.type === f);
  if (!state.shots.length) { box.innerHTML = '<p class="empty">Chưa có cảnh. Thêm footage để bắt đầu.</p>'; return; }
  if (!list.length) { box.innerHTML = '<p class="empty">Không có cảnh loại này.</p>'; return; }
  const outs = [...new Set(state.shots.map(s => s.outfit))].sort();
  box.innerHTML = list.map(s => {
    const src = state.sources.find(x => x.id === s.src);
    return '<div class="shot' + (s.off ? ' off' : '') + (s.star ? ' star' : '') + '" data-id="' + esc(s.id) + '"><img alt="Cảnh ' + esc(TYPES[s.type]) + '" src="' + s.thumb + '">' +
      '<div class="meta"><span><span class="tag t-' + s.type + '">' + esc(TYPES[s.type]) + '</span> ' + fmt2(s.b - s.a) + '</span>' +
      '<span class="note" style="margin:0">' + esc((state.sources.indexOf(src) + 1) + ' · ' + S.fmt(s.a) + '–' + S.fmt(s.b)) + '</span>' +
      '<select data-k="type" aria-label="Loại cảnh">' + Object.keys(TYPES).map(t => '<option value="' + t + '"' + (t === s.type ? ' selected' : '') + '>' + TYPES[t] + '</option>').join('') + '</select>' +
      '<select data-k="outfit" aria-label="Outfit">' + [...new Set(outs.concat(OUTFITS.slice(0, 3)))].sort().map(o => '<option value="' + o + '"' + (o === s.outfit ? ' selected' : '') + '>Outfit ' + o + '</option>').join('') + '</select>' +
      '<div class="bt"><button data-k="star" aria-label="Ưu tiên" aria-pressed="' + s.star + '">★</button><button data-k="off" aria-label="Không dùng" aria-pressed="' + s.off + '">⊘</button></div></div></div>';
  }).join('');
  box.querySelectorAll('.shot').forEach(el => {
    const s = state.shots.find(x => x.id === el.dataset.id);
    el.querySelector('img').onclick = () => previewShot(s);
    el.querySelector('[data-k=type]').onchange = e => { s.type = e.target.value; renderShots(); autoBuild(); };
    el.querySelector('[data-k=outfit]').onchange = e => { s.outfit = e.target.value; s.outfitManual = true; autoBuild(); };
    el.querySelector('[data-k=star]').onclick = () => { s.star = !s.star; if (s.star) s.off = false; renderShots(); autoBuild(); };
    el.querySelector('[data-k=off]').onclick = () => { s.off = !s.off; if (s.off) s.star = false; renderShots(); autoBuild(); };
  });
}
$('fxFilter').onchange = renderShots;

/* ---------- music & beats ---------- */
let actx = null;
const AC = () => (actx = actx || new (window.AudioContext || window.webkitAudioContext)());
$('fxMusic').onchange = async e => {
  const f = e.target.files[0]; e.target.value = ''; if (!f) return;
  $('fxMusicName').textContent = 'Đang đọc nhạc…';
  try {
    const buf = await AC().decodeAudioData(await f.arrayBuffer());
    const a = analyzeBeats(buf);
    state.music = {buf, name: f.name, bpm: a.bpm, first: a.first, beats: a.beats};
    $('fxMusicName').textContent = f.name + ' · ' + S.fmt(buf.duration);
    $('fxBpm').value = a.bpm.toFixed(1); $('fxOff').value = a.first.toFixed(2);
    beatInfo(); autoBuild();
  } catch (err) { $('fxMusicName').textContent = 'Không đọc được file nhạc này (thử MP3, M4A hoặc WAV).'; }
};
$('fxBpm').oninput = () => { const b = +$('fxBpm').value; if (b >= 60 && b <= 200) { if (state.music) { state.music.bpm = b; } else state.bpmManual = b; persist(); beatInfo(); autoBuild(); } };
$('fxOff').oninput = () => { beatInfo(); stop(); drawAt(state.t); };
$('fxLen').onchange = () => { state.len = +$('fxLen').value; persist(); autoBuild(); };
/** Onset envelope (log-energy flux of the high-passed signal) → tempo by autocorrelation (weighted toward 90–130 BPM) → beat phase. */
function analyzeBeats(buf){
  const sr = buf.sampleRate, hop = 512, ch = [buf.getChannelData(0), buf.numberOfChannels > 1 ? buf.getChannelData(1) : null];
  const n = Math.floor(buf.length / hop), env = new Float32Array(n); let prevE = 0, prevX = 0;
  for (let i = 0; i < n; i++) {
    let e = 0;
    for (let j = i * hop; j < (i + 1) * hop; j++) { const x = ch[1] ? (ch[0][j] + ch[1][j]) / 2 : ch[0][j]; const d = x - prevX; prevX = x; e += d * d; }
    const le = Math.log(1 + 1000 * e); env[i] = Math.max(0, le - prevE); prevE = le;
  }
  const fr = sr / hop, minL = Math.floor(fr * 60 / 180), maxL = Math.ceil(fr * 60 / 70);
  let bestL = minL, bestV = -1;
  const ac = [];
  for (let L = minL; L <= maxL; L++) {
    let v = 0; for (let i = 0; i + L < n; i++) v += env[i] * env[i + L];
    const bpm = 60 * fr / L, w = Math.exp(-0.5 * Math.pow(Math.log2(bpm / 112) / 0.45, 2));
    ac[L] = v; if (v * w > bestV) { bestV = v * w; bestL = L; }
  }
  let Lf = bestL; const a0 = ac[bestL - 1], a1 = ac[bestL], a2 = ac[bestL + 1];
  if (a0 != null && a2 != null) { const den = a0 - 2 * a1 + a2; if (den) Lf = bestL + 0.5 * (a0 - a2) / den; }
  const bpm = 60 * fr / Lf;
  let bestP = 0, bestS = -1;
  for (let p = 0; p < Lf; p++) { let s = 0; for (let x = p; x < n; x += Lf) s += env[Math.round(x)] || 0; if (s > bestS) { bestS = s; bestP = p; } }
  const first = bestP / fr, beats = []; for (let t = first; t < buf.duration; t += 60 / bpm) beats.push(t);
  return {bpm, first, beats};
}
function beatInfo(){
  const bl = beatLen(), off = +$('fxOff').value || 0;
  $('fxBeatInfo').textContent = (state.music ? 'Nhạc ' + state.music.name + ': ' : 'Không có nhạc: ') + (60 / bl).toFixed(1) + ' BPM · 1 nhịp = ' + bl.toFixed(3) + 's · cắt trên lưới nửa nhịp ' + (bl / 2).toFixed(3) + 's' + (state.music ? ' · video bắt đầu ở giây ' + off.toFixed(2) + ' của nhạc' : '');
}

/* ---------- structure ---------- */
function structure(){
  const base = state.preset === 'learn' && state.learned ? state.learned : PRESETS[state.preset === 'one' ? 'one' : 'ref'];
  let slots = base.map(([type, beats, mode, label, o]) => ({type, beats, mode, label, o}));
  if (state.len) {
    const bl = beatLen(), sum = slots.reduce((a, s) => a + s.beats, 0), f = state.len / (sum * bl);
    slots.forEach(s => { s.beats = Math.min(3, Math.max(0.75, Math.round(s.beats * f * 4) / 4)); });
  }
  return slots;
}
function renderSlots(){
  const sl = structure(), bl = beatLen();
  $('fxSlots').innerHTML = sl.map(s => '<li><span class="tag t-' + s.type + '">' + TYPES[s.type] + '</span> ' + esc(s.label) + ' <span>· ' + s.beats + ' nhịp (' + (s.beats * bl).toFixed(2) + 's)' + (s.o ? ' · outfit 2' : '') + '</span></li>').join('');
  $('fxRefRow').hidden = state.preset !== 'learn';
}
$('fxPreset').onchange = () => { state.preset = $('fxPreset').value; persist(); renderSlots(); autoBuild(); };
$('fxRef').onchange = async e => {
  const f = e.target.files[0]; e.target.value = ''; if (!f) return;
  $('fxRefInfo').textContent = 'Đang phân tích reference…';
  try {
    const src = {id: 'ref', name: f.name, url: URL.createObjectURL(f), outfit: 'auto'};
    const shots = await scanSource(src, (p, m) => { $('fxRefInfo').textContent = 'Đang phân tích reference: ' + m; });
    let bpm = 100;
    try { const buf = await AC().decodeAudioData(await f.arrayBuffer()); bpm = analyzeBeats(buf).bpm; } catch (err) {}
    const bl = 60 / bpm, cols = [];
    const learned = shots.map((s, i) => {
      let o = 0;
      if (s.color && s.color[0]) { o = cols.findIndex(c => Math.hypot(c[0] - s.color[0][0], c[1] - s.color[0][1], c[2] - s.color[0][2]) < 48); if (o < 0) { cols.push(s.color[0]); o = cols.length - 1; } }
      const beats = Math.max(0.75, Math.round((s.b - s.a + 0.08) / bl * 4) / 4);
      const mode = beats >= 1.5 || s.type === 'detail' ? 'hold' : (i && shots[i - 1].type === s.type ? 'jump' : 'move');
      return [s.type, beats, mode, TYPES[s.type] + (mode === 'hold' ? ' · giữ' : mode === 'jump' ? ' · jump cut' : ''), Math.min(o, 1)];
    });
    URL.revokeObjectURL(src.url);
    if (learned.length < 3) throw new Error('reference quá ít cảnh');
    state.learned = learned; persist();
    $('fxRefInfo').textContent = 'Đã học ' + learned.length + ' cảnh, nhạc ~' + bpm.toFixed(0) + ' BPM. Chỉ lưu cấu trúc (loại cảnh, số nhịp), không lưu hình hay nhạc.';
    renderSlots(); autoBuild();
  } catch (err) { $('fxRefInfo').textContent = 'Không phân tích được: ' + (err && err.message || err); }
};

/* ---------- auto edit ---------- */
function motionAt(sh, t0, t1){ const xs = sh.motion.filter(x => x.t >= t0 && x.t <= t1); return xs.length ? xs.reduce((a, x) => a + x.m, 0) / xs.length : 0; }
function autoBuild(){
  renderSlots(); beatInfo();
  stop();
  const pool = state.shots.filter(s => !s.off);
  if (!pool.length) { state.items = []; renderTimeline(); return; }
  const slots = structure(), bl = beatLen();
  const all = pool.flatMap(s => s.motion.map(x => x.m)).sort((a, b) => a - b), mScale = all[Math.floor(all.length * .9)] || 1;
  const order = []; pool.slice().sort((a, b) => state.sources.findIndex(s => s.id === a.src) - state.sources.findIndex(s => s.id === b.src) || a.a - b.a).forEach(s => { if (!order.includes(s.outfit)) order.push(s.outfit); });
  const used = []; const items = [];
  slots.forEach((slot, si) => {
    const d = slot.beats * bl, want = order.length > 1 ? order[slot.o % order.length] : null, prev = items[items.length - 1];
    let best = null;
    const pick = relax => FALLBACK[relax ? 'medium' : slot.type].concat(relax ? ['detail', 'full', 'close'] : []).forEach((ty, fi) => {
      pool.filter(s => s.type === ty && s.b - s.a >= Math.min(d, relax ? 0.4 : 0.5)).forEach(s => {
        const len = Math.min(d, s.b - s.a);
        for (let st = s.a; st + len <= s.b + 1e-6; st += 0.125) {
          const en = st + len, ov = used.some(u => u.src === s.src && st < u.b + (relax ? 0 : 0.15) && en > u.a - (relax ? 0 : 0.15));
          if (ov && !relax) continue;
          const mv = motionAt(s, st, st + Math.min(0.45, len)) / mScale, before = motionAt(s, st - 0.35, st) / mScale, all = motionAt(s, st, en) / mScale;
          let sc = slot.mode === 'hold' ? 1 - all : 0.6 + mv - 0.5 * before;
          sc -= fi * 1.2;
          if (want && s.outfit !== want) sc -= 2;
          if (s.star) sc += 1.5;
          if (used.some(u => u.shot === s.id)) sc -= 0.8;
          if (prev && prev.shot === s.id) sc += slot.mode === 'jump' && st >= prev.in + prev.dur + 0.5 ? 1.2 : -1.5;
          if (len < d) sc -= (d - len) * 2;
          if (ov) sc -= 3;
          if (relax && ty !== slot.type) sc -= 1;
          if (!best || sc > best.sc) best = {sc, s, st, len};
        }
      });
    });
    pick(false);
    if (!best) pick(true);
    if (!best) return;
    used.push({src: best.s.src, shot: best.s.id, a: best.st, b: best.st + best.len});
    items.push({shot: best.s.id, src: best.s.src, type: slot.type, label: slot.label, mode: slot.mode, in: best.st, beats: Math.max(0.5, Math.floor(best.len / bl * 4 + 1e-6) / 4), dur: best.len});
  });
  items.forEach(it => { it.dur = it.beats * bl; });
  state.items = items; state.sel = -1; state.t = 0;
  prepElements(); renderTimeline();
}
$('fxAuto').onclick = autoBuild;

/* ---------- timeline ---------- */
const total = () => state.items.reduce((a, it) => a + it.dur, 0);
const startOf = i => state.items.slice(0, i).reduce((a, it) => a + it.dur, 0);
function shotOf(it){ return state.shots.find(s => s.id === it.shot); }
function srcOf(it){ return state.sources.find(s => s.id === it.src); }
function renderTimeline(){
  const T = total(), bl = beatLen(), tr = $('fxTrack');
  const it = state.items;
  let html = '';
  if (T) for (let b = 0; b <= T / bl * 2 + 0.01; b++) html += '<i class="bt' + (b % 2 ? ' h' : '') + '" style="left:' + (b * bl / 2 / T * 100).toFixed(3) + '%"></i>';
  it.forEach((x, i) => { const a = startOf(i); html += '<div class="it t-' + x.type + (i === state.sel ? ' sel' : '') + '" data-i="' + i + '" title="' + esc(TYPES[x.type] + ' · ' + fmt2(x.dur)) + '" style="left:' + (a / T * 100) + '%;width:' + (x.dur / T * 100) + '%">' + (i + 1) + '</div>'; });
  html += '<i class="ph" id="fxPh" style="left:0"></i>';
  tr.innerHTML = T ? html : '<p class="empty" style="padding:24px 12px">Timeline sẽ hiện khi có footage.</p>';
  tr.querySelectorAll('.it').forEach(el => el.onclick = () => { state.sel = +el.dataset.i; seekTo(startOf(state.sel) + 0.01); renderTimeline(); });
  $('fxRows').innerHTML = it.map((x, i) => {
    const a = startOf(i), sh = shotOf(x), s = srcOf(x), si = state.sources.indexOf(s) + 1;
    return '<tr' + (i === state.sel ? ' class="sel"' : '') + '><td>' + (i + 1) + '</td><td class="ac">' + fmtS(a) + ' → ' + fmtS(a + x.dur) + '</td><td><span class="tag t-' + x.type + '">' + TYPES[x.type] + '</span><br><span class="note">' + esc(x.label) + '</span></td>' +
      '<td>' + esc(si + '. ' + (s ? s.name : '')) + '<br><label class="note">vào <input type="number" step="0.05" min="' + (sh ? sh.a.toFixed(2) : 0) + '" max="' + (sh ? (sh.b - 0.1).toFixed(2) : 0) + '" value="' + x.in.toFixed(2) + '" data-i="' + i + '" data-k="in" aria-label="Điểm vào cảnh ' + (i + 1) + '"></label> → ' + (x.in + x.dur).toFixed(2) + 's</td>' +
      '<td class="ac" style="text-align:right"><input type="number" step="0.25" min="0.5" max="4" value="' + x.beats + '" data-i="' + i + '" data-k="beats" aria-label="Số nhịp cảnh ' + (i + 1) + '"> nhịp<br><span class="note">' + fmt2(x.dur) + '</span></td>' +
      '<td class="ac"><button data-i="' + i + '" data-k="up" aria-label="Lên"' + (i ? '' : ' disabled') + '>↑</button> <button data-i="' + i + '" data-k="down" aria-label="Xuống"' + (i < it.length - 1 ? '' : ' disabled') + '>↓</button> <button data-i="' + i + '" data-k="swap" title="Đổi sang cảnh khác cùng loại">Đổi</button> <button data-i="' + i + '" data-k="del" aria-label="Bỏ cảnh">×</button></td></tr>';
  }).join('');
  $('fxRows').querySelectorAll('input').forEach(inp => inp.onchange = () => {
    const x = state.items[+inp.dataset.i], sh = shotOf(x);
    if (inp.dataset.k === 'beats') { x.beats = Math.max(0.5, Math.min(4, Math.round(+inp.value * 4) / 4 || 1)); x.dur = x.beats * beatLen(); if (sh && x.in + x.dur > sh.b) x.in = Math.max(sh.a, sh.b - x.dur); }
    else if (sh) x.in = Math.max(sh.a, Math.min(sh.b - 0.1, +inp.value || sh.a));
    prepElements(); renderTimeline();
  });
  $('fxRows').querySelectorAll('button').forEach(b => b.onclick = () => {
    const i = +b.dataset.i, k = b.dataset.k, arr = state.items;
    if (k === 'up') [arr[i - 1], arr[i]] = [arr[i], arr[i - 1]];
    if (k === 'down') [arr[i + 1], arr[i]] = [arr[i], arr[i + 1]];
    if (k === 'del') arr.splice(i, 1);
    if (k === 'swap') swapShot(i);
    state.sel = k === 'del' ? -1 : k === 'up' ? i - 1 : k === 'down' ? i + 1 : i;
    stop(); prepElements(); renderTimeline();
  });
  const n = it.length;
  $('fxTotal').textContent = '';
  if (n) $('fxTotal').textContent = n + ' cảnh · tổng ' + fmt2(T) + ' · ' + (T / bl).toFixed(2) + ' nhịp ở ' + (60 / bl).toFixed(1) + ' BPM · ' + (n - 1) + ' điểm cắt';
  $('fxExport').disabled = !n || !!state.rec;
  $('fxSeek').value = T ? Math.round(state.t / T * 1000) : 0;
  qc(); drawAt(state.t);
}
function swapShot(i){
  const x = state.items[i], cands = state.shots.filter(s => !s.off && s.type === x.type && s.b - s.a >= 0.5);
  if (cands.length < 2) return;
  const k = cands.findIndex(s => s.id === x.shot), s = cands[(k + 1) % cands.length];
  x.shot = s.id; x.src = s.src; x.in = s.a; if (s.b - s.a < x.dur) { x.beats = Math.max(0.5, Math.floor((s.b - s.a) / beatLen() * 4) / 4); x.dur = x.beats * beatLen(); }
}
$('fxCopy').onclick = async () => {
  const bl = beatLen(), lines = ['HTA fashion cut · ' + (60 / bl).toFixed(1) + ' BPM · ' + fmt2(total()) + (state.music ? ' · nhạc ' + state.music.name + ' từ ' + (+$('fxOff').value || 0).toFixed(2) + 's' : '')];
  state.items.forEach((x, i) => { const a = startOf(i), s = srcOf(x); lines.push((i + 1) + '\t' + fmtS(a) + '–' + fmtS(a + x.dur) + '\t' + TYPES[x.type] + '\t' + (s ? s.name : '') + ' @ ' + x.in.toFixed(2) + '–' + (x.in + x.dur).toFixed(2) + 's\t' + x.label); });
  lines.push('Beat (giây trên timeline): ' + beatsOnTimeline().map(t => t.toFixed(2)).join(', '));
  try { await navigator.clipboard.writeText(lines.join('\n')); $('fxCopy').textContent = 'Đã copy'; } catch (e) { $('fxCopy').textContent = 'Không copy được'; }
  setTimeout(() => { $('fxCopy').textContent = 'Copy timeline'; }, 1600);
};
function beatsOnTimeline(){ const bl = beatLen(), T = total(), out = []; for (let t = 0; t <= T + 1e-6; t += bl) out.push(t); return out; }

/* ---------- QC ---------- */
function qc(){
  const it = state.items, T = total(), bl = beatLen(), out = [];
  if (!it.length) { $('fxQC').innerHTML = '<li><span></span><span class="note" style="margin:0">Chưa có timeline.</span></li>'; return; }
  const add = (ok, t) => out.push([ok, t]);
  const fullLong = it.filter(x => x.type === 'full' && x.dur >= 0.85);
  add(fullLong.length > 0, fullLong.length ? 'Toàn thân giữ đủ lâu để nhìn form: ' + fullLong.length + ' cảnh ≥ 0,85s' : 'Chưa có cảnh toàn thân nào ≥ 0,85s');
  const det = it.filter(x => x.type === 'detail').length;
  add(det >= 2, det >= 2 ? det + ' cảnh detail (vải, đường may, cạp…)' : 'Mới có ' + det + ' cảnh detail, nên có ít nhất 2');
  const kinds = new Set(it.map(x => x.type)).size; let run = 1, maxRun = 1;
  for (let i = 1; i < it.length; i++) { run = it[i].type === it[i - 1].type ? run + 1 : 1; maxRun = Math.max(maxRun, run); }
  add(kinds >= 3 && maxRun <= 2, kinds + ' loại khung hình' + (maxRun > 2 ? ', nhưng có ' + maxRun + ' cảnh cùng loại liền nhau' : ', xen kẽ tốt'));
  const mv = it.filter(x => x.mode !== 'hold'), sc = state.shots.flatMap(s => s.motion.map(m => m.m)).sort((a, b) => a - b), thr = sc[Math.floor(sc.length * .5)] || 0;
  const onMove = mv.filter(x => { const sh = shotOf(x); return sh && motionAt(sh, x.in, x.in + 0.4) >= thr; }).length;
  add(!mv.length || onMove / mv.length >= .5, onMove + '/' + mv.length + ' điểm cắt rơi đúng lúc người mẫu bắt đầu chuyển động');
  let rep = 0; for (let i = 1; i < it.length; i++) if (it[i].shot === it[i - 1].shot && it[i].mode !== 'jump') rep++;
  const dupe = it.filter((x, i) => it.some((y, j) => j < i && y.src === x.src && x.in < y.in + y.dur && x.in + x.dur > y.in)).length;
  add(!rep && !dupe, rep || dupe ? (dupe ? dupe + ' cảnh dùng lại đúng đoạn đã dùng. ' : '') + (rep ? rep + ' chỗ hai cảnh liền nhau cùng một pose' : '') : 'Không lặp pose, không dùng lại đoạn đã dùng');
  const fast = it.filter(x => x.dur < 0.45).length;
  add(!fast, fast ? fast + ' cảnh ngắn hơn 0,45s, khó kịp nhìn sản phẩm' : 'Cảnh ngắn nhất ' + fmt2(Math.min(...it.map(x => x.dur))) + ', đủ để nhìn sản phẩm');
  const ds = it.map(x => x.dur), mean = ds.reduce((a, b) => a + b, 0) / ds.length, sd = Math.sqrt(ds.reduce((a, b) => a + (b - mean) ** 2, 0) / ds.length);
  const still = it.filter(x => { const sh = shotOf(x); return sh && motionAt(sh, x.in, x.in + x.dur) < thr * .4; }).length;
  add(sd > 0.08 && still / it.length < .6, sd <= 0.08 ? 'Các cảnh dài bằng nhau, dễ thành slideshow' : still / it.length >= .6 ? 'Nhiều cảnh gần như đứng yên, dễ thành slideshow' : 'Có cảnh nhanh xen cảnh giữ lâu, không bị cảm giác slideshow');
  const offGrid = it.filter(x => Math.abs(x.beats * 2 - Math.round(x.beats * 2)) > 1e-6).length;
  add(true, 'Mọi điểm cắt nằm trên lưới nhịp' + (offGrid ? ' (' + offGrid + ' cảnh lệch ¼ nhịp để giữ chuyển động tự nhiên)' : ' nửa nhịp') + (state.music ? '' : '. Chưa có nhạc: kiểm lại khi thêm nhạc'));
  add(T >= 9.5 && T <= 15.5, 'Tổng ' + fmt2(T) + (T < 9.5 ? ', ngắn hơn 10s' : T > 15.5 ? ', dài hơn 15s' : ', trong khoảng 10–15s'));
  add(true, 'Chỉ cắt thẳng: không swipe, zoom, spin, glitch, flash hay SFX');
  $('fxQC').innerHTML = out.map(([ok, t]) => '<li><span class="' + (ok ? 'ok' : 'wn') + '">' + (ok ? '✓' : '!') + '</span><span>' + esc(t) + '</span></li>').join('');
}

/* ---------- playback & render ---------- */
const ctx = cv.getContext('2d');
let els = new Map(), prepTimer = null, curIdx = -1, raf = 0;
function prepElements(){
  clearTimeout(prepTimer);
  prepTimer = setTimeout(() => {
    const keep = new Map();
    state.items.forEach((x, i) => {
      const key = i + ':' + x.src;
      let v = els.get(key); if (!v) { const s = srcOf(x); if (!s) return; v = mkVideo(s.url); }
      keep.set(key, v); x.el = v; v.currentTime = x.in;
    });
    els.forEach((v, k) => { if (!keep.has(k)) { v.pause(); v.removeAttribute('src'); v.load(); } });
    els = keep; drawAt(state.t);
  }, 60);
}
function idxAt(t){ let a = 0; for (let i = 0; i < state.items.length; i++) { const d = state.items[i].dur; if (t < a + d) return i; a += d; } return state.items.length - 1; }
function paint(v){
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  if (v && v.readyState >= 2) coverDraw(ctx, v, W, H);
  else { ctx.fillStyle = '#1b1b1b'; ctx.fillRect(0, 0, W, H); ctx.fillStyle = '#9a9a9a'; ctx.font = '600 40px "Inter Tight", Helvetica, sans-serif'; ctx.textAlign = 'center'; ctx.fillText(state.items.length ? 'Đang tải cảnh…' : 'Thêm footage để dựng', W / 2, H / 2); }
}
async function drawAt(t){
  if (!state.active || state.playing) return;
  const T = total(); state.t = Math.max(0, Math.min(t, T));
  if (!state.items.length) { paint(null); updTime(); return; }
  const i = idxAt(state.t), x = state.items[i]; curIdx = i;
  if (x.el) { await seek(x.el, x.in + (state.t - startOf(i))); }
  if (!state.playing) paint(x.el);
  updTime();
}
function updTime(){
  const T = total();
  $('fxTime').textContent = fmtS(state.t) + ' / ' + fmtS(T);
  if (document.activeElement !== $('fxSeek')) $('fxSeek').value = T ? Math.round(state.t / T * 1000) : 0;
  const ph = $('fxPh'); if (ph) ph.style.left = (T ? state.t / T * 100 : 0) + '%';
  const x = state.items[idxAt(state.t)];
  $('fxNow').textContent = x ? 'Cảnh ' + (idxAt(state.t) + 1) + ' · ' + TYPES[x.type] + ' · ' + x.label : '';
}
function seekTo(t){ stop(); drawAt(t); }
$('fxSeek').oninput = e => seekTo(e.target.value / 1000 * total());
let musicNode = null, gainNode = null, dest = null;
function startMusic(at, toDest){
  if (!state.music) return;
  const ac = AC(); if (ac.state === 'suspended') ac.resume();
  musicNode = ac.createBufferSource(); musicNode.buffer = state.music.buf;
  gainNode = ac.createGain(); musicNode.connect(gainNode); gainNode.connect(ac.destination);
  if (toDest) { dest = dest || ac.createMediaStreamDestination(); gainNode.connect(dest); }
  const T = total(), now = ac.currentTime;
  gainNode.gain.setValueAtTime(1, now); gainNode.gain.setValueAtTime(1, now + Math.max(0, T - at - 0.45)); gainNode.gain.linearRampToValueAtTime(0, now + Math.max(0.05, T - at));
  musicNode.start(0, (+$('fxOff').value || 0) + at);
}
function stopMusic(){ try { musicNode && musicNode.stop(); } catch (e) {} musicNode = null; }
async function play(fromT, recording){
  if (!state.items.length) return;
  const T = total(); if (fromT >= T - 0.05) fromT = 0;
  state.t = fromT;
  const i0 = idxAt(fromT), x0 = state.items[i0];
  for (const x of state.items) if (x.el && x.el.readyState < 2) await once(x.el, 'loadeddata', 3000);
  if (x0.el) await seek(x0.el, x0.in + fromT - startOf(i0));
  state.playing = true; $('fxPlay').textContent = '❚❚';
  curIdx = -1;
  state.t0 = performance.now() - fromT * 1000;
  startMusic(fromT, recording);
  const tick = () => {
    if (!state.playing) return;
    const t = (performance.now() - state.t0) / 1000;
    if (t >= T) { state.t = T; finishPlay(); return; }
    state.t = t;
    const i = idxAt(t), x = state.items[i];
    if (i !== curIdx) {
      const old = state.items[curIdx];
      if (old && old.el && old.el !== x.el) { old.el.pause(); }
      curIdx = i;
      if (x.el) { const want = x.in + (t - startOf(i)); if (Math.abs(x.el.currentTime - want) > 0.08) x.el.currentTime = want; x.el.play().catch(() => {}); }
      // pre-seek the next element so the next hard cut is instant
      const nx = state.items[i + 1]; if (nx && nx.el && nx.el !== x.el) { nx.el.pause(); nx.el.currentTime = nx.in; }
    }
    paint(x.el); updTime();
    if (state.rec) $('fxEProg').style.width = (t / T * 100).toFixed(1) + '%';
    raf = requestAnimationFrame(tick);
  };
  raf = requestAnimationFrame(tick);
}
function stop(){
  if (!state.playing) return;
  state.playing = false; cancelAnimationFrame(raf); stopMusic();
  state.items.forEach(x => x.el && x.el.pause());
  $('fxPlay').textContent = '▶';
}
function finishPlay(){ stop(); if (state.rec) { if (state.rec.state !== 'inactive') state.rec.stop(); } else drawAt(0); }
$('fxPlay').onclick = () => { if (state.rec) return; if (state.playing) { const t = state.t; stop(); drawAt(t); } else play(state.t, false); };
async function previewShot(s){
  stop(); const v = mkVideo(state.sources.find(x => x.id === s.src).url);
  await loaded(v); await seek(v, s.a); paint(v);
  $('fxNow').textContent = 'Xem cảnh: ' + TYPES[s.type] + ' · ' + S.fmt(s.a) + '–' + S.fmt(s.b) + ' · bấm ▶ để phát timeline';
  v.play().catch(() => {});
  const step = () => { if (state.playing || v.paused || v.currentTime >= s.b) { v.pause(); return; } paint(v); requestAnimationFrame(step); };
  requestAnimationFrame(step);
}

/* ---------- export ---------- */
function pickMime(){
  const list = ['video/mp4;codecs=avc1.640028,mp4a.40.2', 'video/mp4;codecs=avc1.4d0028,mp4a.40.2', 'video/mp4;codecs=avc1.640028', 'video/mp4', 'video/webm;codecs=vp9,opus', 'video/webm'];
  return list.find(m => window.MediaRecorder && MediaRecorder.isTypeSupported(m)) || '';
}
$('fxQual').onchange = persist;
$('fxExport').onclick = async () => {
  if (state.rec || !state.items.length) return;
  if (!window.MediaRecorder || !cv.captureStream) { $('fxStatus').textContent = 'Trình duyệt này không ghi được video. Dùng Chrome hoặc Edge trên máy tính.'; return; }
  stop();
  const mime = pickMime(), stream = cv.captureStream(30);
  if (state.music) { const ac = AC(); dest = dest || ac.createMediaStreamDestination(); dest.stream.getAudioTracks().forEach(t => stream.addTrack(t)); }
  const chunks = []; let cancelled = false;
  try { state.rec = new MediaRecorder(stream, {mimeType: mime || undefined, videoBitsPerSecond: (+$('fxQual').value || 12) * 1e6}); }
  catch (e) { state.rec = null; $('fxStatus').textContent = 'Không khởi tạo được bộ ghi video.'; return; }
  state.rec.ondataavailable = e => { if (e.data.size) chunks.push(e.data); };
  $('fxCancel').hidden = false; $('fxCancel').onclick = () => { cancelled = true; finishPlay(); };
  state.rec.onstop = () => {
    const ext = (mime || state.rec.mimeType || '').includes('mp4') ? 'mp4' : 'webm';
    state.rec = null; $('fxCancel').hidden = true; renderTimeline();
    if (cancelled) { $('fxStatus').textContent = 'Đã huỷ.'; $('fxEProg').style.width = '0%'; return; }
    const blob = new Blob(chunks, {type: ext === 'mp4' ? 'video/mp4' : 'video/webm'});
    const name = 'hta-fashion-' + new Date().toISOString().slice(0, 10) + '-' + Math.round(total()) + 's.' + ext;
    S.setExport(blob, name);
    $('fxEProg').style.width = '100%';
    $('fxStatus').textContent = 'Xong · 1080×1920 · ' + fmt2(total()) + ' · ' + (blob.size / 1048576).toFixed(1) + ' MB · ' + ext.toUpperCase() + (ext !== 'mp4' ? ' (trình duyệt này không ghi được MP4)' : '');
    const v = document.createElement('video'); v.src = URL.createObjectURL(blob); v.controls = true; v.playsInline = true;
    const row = document.createElement('div'); row.className = 'row'; row.style.marginTop = '12px';
    const dl = document.createElement('button'); dl.className = 'primary'; dl.textContent = 'Tải ' + ext.toUpperCase(); dl.onclick = () => S.offer(blob, name);
    const pb = document.createElement('button'); pb.className = 'go'; pb.textContent = 'Chốt video này →'; pb.onclick = S.toPub;
    row.append(dl, pb); $('fxOut').innerHTML = ''; $('fxOut').append(v, row);
    S.offer(blob, name);
  };
  $('fxOut').innerHTML = ''; $('fxEProg').style.width = '0%'; $('fxStatus').textContent = 'Đang dựng ' + fmt2(total()) + '…';
  $('fxExport').disabled = true;
  state.rec.start(250);
  await play(0, true);
};

/* ---------- activation ---------- */
window.HTFashion = {
  activate(on){
    state.active = on;
    if (on) { if (cv.width !== W) { cv.width = W; cv.height = H; } renderSlots(); beatInfo(); renderTimeline(); drawAt(state.t); }
    else { stop(); }
  }
};
renderSources(); renderShots(); renderSlots(); beatInfo(); qc();
if (S.getTpl && S.getTpl() === 'fashion') window.HTFashion.activate(true);
})();
