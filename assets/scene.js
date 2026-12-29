// Plays one scene. Each step stays open for as long as its text takes to read.
// The stylesheets draw everything from data-step, .open and .paused.
// The page says what is special about its scene:
//   .scene   data-count-step, data-count-to, data-count-ms: one step counts up
//   .status  data-steps: one text per step, split by |, # is the count.
//            Any machine that changes can have one.
const scene = document.querySelector('.scene');
const steps = [...scene.querySelectorAll('.steps button')];
const panels = [...scene.querySelectorAll('.panel:not(.about)')];
const devices = [...scene.querySelectorAll('.device')];
const toggle = scene.querySelector('.toggle');
const statuses = [...scene.querySelectorAll('.status')].map(element => ({
  element,
  texts: element.dataset.steps.split('|'),
}));
const counter = scene.querySelector('.count');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

const LAST = steps.length - 1;
const COUNT_STEP = Number(scene.dataset.countStep);
const COUNT_TO = Number(scene.dataset.countTo);
const COUNT_MS = Number(scene.dataset.countMs);
const COUNT_MARGIN_MS = 200;   // a few frames more, so the count reaches its end
const WORDS_PER_MINUTE = 238;  // average silent reading speed (Brysbaert, 2019)
const LOOK_MS = 2000;          // a moment for the drawing before reading
const LONGEST_FRAME_MS = 100;  // a hidden tab gets no frames; the scene waits for the reader
const DURATIONS = panels.map(readingTime);

let step = 0;
let readMs = 0;         // time in this step; stands still while paused
let drawnMs = 0;        // time since this step opened; the drawing plays even when paused
let playing = !reducedMotion.matches;
let openDevice = null;  // the device whose details are open
let lastFrame = performance.now();

steps.forEach((button, i) => button.addEventListener('click', () => showStep(i)));
devices.forEach(device => device.addEventListener('click', () => toggleDevice(device)));
toggle.addEventListener('click', () => setPlaying(!playing));
addEventListener('keydown', onKey);

showStep(0);
requestAnimationFrame(now => {
  lastFrame = now;
  onFrame(now);
});

// In the page, links inside .explain share a line: a line break between them
// would count as one more word.
function readingTime(panel) {
  const words = panel.querySelector('.explain').textContent.trim().split(/\s+/).length;
  return LOOK_MS + words / WORDS_PER_MINUTE * 60000;
}

function showStep(wanted) {
  step = Math.max(0, Math.min(LAST, wanted));
  readMs = 0;
  drawnMs = 0;
  openDevice = null;

  // Clearing data-step first restarts the packets on the wires too.
  scene.removeAttribute('data-step');
  openPanel(panels[step]);
  scene.dataset.step = step;
  draw();
}

function toggleDevice(device) {
  playing = false;
  if (openDevice === device) {
    closeDevice();
  } else {
    openDevice = device;
    openPanel(document.getElementById(device.getAttribute('aria-controls')));
  }
  draw();
}

function closeDevice() {
  openDevice = null;
  drawnMs = 0;
  openPanel(panels[step]);
}

function setPlaying(on) {
  if (on && openDevice) closeDevice();
  if (on && atEnd()) showStep(0);
  playing = on;
  draw();
}

function atEnd() {
  return step === LAST && readMs >= DURATIONS[LAST];
}

function onKey(event) {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (!handleKey(event)) return;
  if (steps.includes(document.activeElement)) steps[step].focus();
}

// Says whether the key means something here.
function handleKey(event) {
  if (event.key === 'ArrowRight') {
    showStep(step + 1);
    return true;
  }
  if (event.key === 'ArrowLeft') {
    showStep(step - 1);
    return true;
  }
  if (event.key === 'Escape' && openDevice) {
    toggleDevice(openDevice);
    return true;
  }
  // On a button or a link, the space bar already does something.
  if (event.key === ' ' && !event.target.closest('button, a')) {
    event.preventDefault();
    if (!event.repeat) setPlaying(!playing);
    return true;
  }
  return false;
}

function onFrame(now) {
  const passed = Math.min(LONGEST_FRAME_MS, now - lastFrame);
  lastFrame = now;
  drawnMs += passed;
  if (playing) {
    readOn(passed);
  } else if (step === COUNT_STEP && drawnMs < COUNT_MS + COUNT_MARGIN_MS) {
    draw();
  }
  requestAnimationFrame(onFrame);
}

function readOn(passed) {
  readMs += passed;
  if (atEnd()) {
    playing = false;
  } else if (readMs >= DURATIONS[step]) {
    showStep(step + 1);
  }
  draw();
}

function openPanel(panel) {
  for (const other of scene.querySelectorAll('.panel')) other.classList.remove('open');
  void panel.offsetWidth;  // restarts the drawing when the same step opens again
  panel.classList.add('open');
}

function draw() {
  scene.classList.toggle('paused', !playing);
  toggle.textContent = toggleLabel();
  steps.forEach(drawStep);
  devices.forEach(device => device.setAttribute('aria-expanded', device === openDevice));

  const count = currentCount();
  counter.textContent = count;
  for (const { element, texts } of statuses) element.textContent = texts[step].replace('#', count);
}

function toggleLabel() {
  if (playing) return 'Pause';
  return atEnd() ? 'Replay' : 'Play';
}

// --p fills the bar above the step's name, from 0 to 1.
function drawStep(button, i) {
  button.style.setProperty('--p', progress(i));
  if (i === step) {
    button.setAttribute('aria-current', 'step');
  } else {
    button.removeAttribute('aria-current');
  }
}

function progress(i) {
  if (i < step) return 1;
  if (i > step) return 0;
  return Math.min(1, readMs / DURATIONS[step]);
}

function currentCount() {
  if (reducedMotion.matches) return COUNT_TO;
  return Math.min(COUNT_TO, Math.floor(drawnMs / COUNT_MS * COUNT_TO));
}
