// Plays one scene. Each step stays open for as long as its text takes to read.
// scene.css draws everything from data-step, .open and .paused.
// The page says what is special about its scene:
//   .scene   data-count-step, data-count-to, data-count-ms: one step counts up
//   .status  data-steps: one text per step, split by |, # is the count.
//            Any machine that changes can have one.
const scene = document.querySelector('.scene');
const steps = [...scene.querySelectorAll('.steps button')];
const panels = [...scene.querySelectorAll('.panel:not(.about)')];
const devices = [...scene.querySelectorAll('.device')];
const toggle = scene.querySelector('.toggle');
const statuses = [...scene.querySelectorAll('.status')].map(el => ({el, texts: el.dataset.steps.split('|')}));
const counter = scene.querySelector('.count');
const still = matchMedia('(prefers-reduced-motion: reduce)');

const LAST = steps.length - 1;
const COUNT_STEP = +scene.dataset.countStep;
const COUNT_TO = +scene.dataset.countTo;
const COUNT_MS = +scene.dataset.countMs;
const WORDS_PER_MINUTE = 238;  // average silent reading speed (Brysbaert, 2019)
const LOOK_MS = 2000;          // a moment for the drawing before reading

const readingTime = panel => {
  const words = panel.querySelector('.explain').textContent.trim().split(/\s+/).length;
  return LOOK_MS + words / WORDS_PER_MINUTE * 60000;
};
const DURATION = panels.map(readingTime);

let step = 0;
let elapsed = 0;     // ms into this step; stands still while paused
let shown = 0;       // ms since this step opened; the drawing plays even when paused
let playing = !still.matches;
let about = null;    // the device whose details are open
let last = performance.now();

function open(panel) {
  for (const p of scene.querySelectorAll('.panel')) p.classList.remove('open');
  void panel.offsetWidth;  // restarts the drawing when the same step opens again
  panel.classList.add('open');
}

function draw() {
  const done = step === LAST && elapsed >= DURATION[LAST];
  scene.classList.toggle('paused', !playing);
  toggle.textContent = playing ? 'Pause' : done ? 'Replay' : 'Play';
  steps.forEach((b, i) => {
    b.style.setProperty('--p', i < step ? 1 : i > step ? 0 : Math.min(1, elapsed / DURATION[step]));
    i === step ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current');
  });
  devices.forEach(d => d.setAttribute('aria-expanded', d === about));
  const count = still.matches ? COUNT_TO : Math.min(COUNT_TO, Math.floor(shown / COUNT_MS * COUNT_TO));
  counter.textContent = count;
  for (const {el, texts} of statuses) el.textContent = texts[step].replace('#', count);
}

function show(next) {
  step = Math.max(0, Math.min(LAST, next));
  elapsed = shown = 0;
  about = null;
  // Clearing data-step first restarts the packets on the wires too.
  scene.removeAttribute('data-step');
  open(panels[step]);
  scene.dataset.step = step;
  draw();
}

function setPlaying(on) {
  if (on && about) { about = null; open(panels[step]); shown = 0; }
  if (on && step === LAST && elapsed >= DURATION[LAST]) show(0);
  playing = on;
  draw();
}

function showDevice(device) {
  playing = false;
  if (about === device) { about = null; shown = 0; open(panels[step]); }
  else { about = device; open(document.getElementById(device.getAttribute('aria-controls'))); }
  draw();
}

// A hidden tab gets no frames, so the scene waits for the reader to come back.
function tick(now) {
  const passed = Math.min(100, now - last);
  last = now;
  shown += passed;
  if (playing) {
    elapsed += passed;
    if (elapsed >= DURATION[step]) step < LAST ? show(step + 1) : playing = false;
    draw();
  } else if (step === COUNT_STEP && shown < COUNT_MS + 200) draw();
  requestAnimationFrame(tick);
}

steps.forEach((b, i) => b.addEventListener('click', () => show(i)));
devices.forEach(d => d.addEventListener('click', () => showDevice(d)));
toggle.addEventListener('click', () => setPlaying(!playing));
addEventListener('keydown', e => {
  if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
  if (e.key === 'ArrowRight') show(step + 1);
  else if (e.key === 'ArrowLeft') show(step - 1);
  else if (e.key === 'Escape' && about) showDevice(about);
  else if (e.key === ' ' && !e.target.closest('button, a')) { e.preventDefault(); if (!e.repeat) setPlaying(!playing); }
  else return;
  if (steps.includes(document.activeElement)) steps[step].focus();
});

show(0);
requestAnimationFrame(now => { last = now; tick(now); });
