"""Reference logic for the overlapping Moore detector."""

from dataclasses import dataclass

RED, GREEN = 1, 0
MEMORIES = ((), (RED,), (RED, GREEN), (RED, GREEN, RED))
OUTPUTS = (0, 0, 0, 1)
TRANSITIONS = (
    {RED: 1, GREEN: 0},
    {RED: 1, GREEN: 2},
    {RED: 3, GREEN: 0},
    {RED: 1, GREEN: 2},
)


@dataclass(frozen=True)
class Question:
    source: int
    signal: int
    hint: str

    @property
    def destination(self):
        return TRANSITIONS[self.source][self.signal]


QUESTIONS = (
    Question(0, RED, "A red pulse matches the beginning of the required signature."),
    Question(0, GREEN, "Green alone cannot begin the signature."),
    Question(1, RED, "The latest red pulse can still begin a new signature."),
    Question(1, GREEN, "The first two required colours now match."),
    Question(2, RED, "The third colour completes the signature."),
    Question(2, GREEN, "Consider whether the ending matches the beginning of the required signature."),
    Question(3, RED, "The newest red pulse can begin another signature."),
    Question(3, GREEN, "The last red pulse of the previous discovery can also begin the next discovery."),
)


def run_detector(signals):
    """Yield the new Moore state and its output after each pulse."""
    state = 0
    for signal in signals:
        state = TRANSITIONS[state][signal]
        yield state, OUTPUTS[state]


def activity_data():
    states = {0}
    steps = []
    for question in QUESTIONS:
        destination = question.destination
        creates = destination not in states
        steps.append({
            "source": question.source,
            "signal": question.signal,
            "destination": destination,
            "hint": question.hint,
            "options": sorted(states),
            "creates": creates,
        })
        states.add(destination)

    demo = (RED, GREEN, RED, GREEN, RED)
    return {
        "memories": MEMORIES,
        "steps": steps,
        "demo": [
            {"signal": signal, "state": state, "detected": bool(output)}
            for signal, (state, output) in zip(demo, run_detector(demo))
        ],
    }


import json

import streamlit as st
from streamlit.components.v1 import html

PAGE_CONFIG = {'page_title': 'Fluorescence Detector', 'page_icon': '🔬', 'initial_sidebar_state': 'collapsed'}
PAGE_CSS = r"""<style>
[data-testid="stHeader"], [data-testid="stToolbar"] {display: none}
.stApp {background: #0b1423}
[data-testid="stMainBlockContainer"] {padding: 0 !important; max-width: none}
iframe[title="st.iframe"] {display: block; width: 100%; border: 0}
[data-testid="stElementContainer"]:has(> iframe[title="st.iframe"]) {flex-basis: auto !important}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] > iframe[title="st.iframe"]) {
  gap: 0;
}
</style>"""

DOCUMENT = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Fluorescence Detector</title>
  <style>:root {
  color-scheme: dark;
  --bg: #0b1423;
  --panel: #142236;
  --card: #192b40;
  --text: #e8eef8;
  --muted: #a6bad1;
  --line: #2b405b;
  --blue: #73adff;
  --red: #ff6877;
  --green: #41dba2;
  font: 16px/1.45 system-ui, sans-serif;
  color: var(--text);
  background: var(--bg);
}
* { box-sizing: border-box }
body { margin: 0 }
main { width: min(100% - 28px, 650px); margin: 0 auto; padding: 21px 0 18px }
header { text-align: center; margin-bottom: 15px }
h1, h2, p { margin: 0 }
h1 { font-size: clamp(1.7rem, 5vw, 2.65rem); line-height: 1.12; letter-spacing: -.05em; margin: 5px 0 7px }
h2 { font-size: 1rem; letter-spacing: -.015em }
.intro { color: var(--muted); font-size: .88rem }
.eyebrow { color: var(--muted); font-weight: 750; font-size: .72rem; letter-spacing: .095em; text-transform: uppercase }
header .eyebrow { color: var(--blue) }
.beacon { width: 7px; height: 7px; display: inline-block; border-radius: 50%; background: var(--blue); box-shadow: 0 0 10px var(--blue); margin-right: 5px }
.signature, .diagram-card, .info, .complete {
  border: 1px solid var(--line); border-radius: 14px; background: var(--panel);
}
.signature {
  position: sticky; top: 0; z-index: 3; min-height: 52px; margin-bottom: 10px;
  padding: 8px 13px; display: flex; justify-content: space-between; align-items: center; gap: 7px;
  background: #152840;
}
#signature { display: flex; align-items: center; gap: clamp(5px, 1.8vw, 12px); color: var(--muted) }
.pulse {
  --signal: var(--red);
  display: inline-grid; place-items: center; flex: none; width: 24px; height: 24px;
  border-radius: 50%; background: var(--signal); color: #101725; box-shadow: 0 0 10px color-mix(in srgb, var(--signal) 42%, transparent);
  font-size: .68rem; font-weight: 850; vertical-align: middle;
}
.green { --signal: var(--green) }
.red { --signal: var(--red) }
.diagram-card { overflow: hidden; background: radial-gradient(ellipse at 50% 28%, #172b45, #111e30 75%) }
.diagram-heading { display: flex; justify-content: space-between; align-items: center; gap: 10px; padding: 10px 13px 6px }
#progress-text { color: var(--muted); font-size: .76rem; font-variant-numeric: tabular-nums }
progress { display: block; appearance: none; width: calc(100% - 26px); height: 4px; margin: 0 13px; border: 0; border-radius: 8px; overflow: hidden; background: #263b55 }
progress::-webkit-progress-bar { background: #263b55 }
progress::-webkit-progress-value { background: var(--blue); transition: width .22s ease }
progress::-moz-progress-bar { background: var(--blue) }
#diagram { display: block; width: 100%; max-height: 320px; margin: 1px auto 0 }
#diagram text { font-family: system-ui, sans-serif; text-anchor: middle; dominant-baseline: central }
.node-outline { stroke: #8da1bb; stroke-width: 2; fill: #142339 }
.node-ring { fill: none; stroke: #8da1bb; stroke-width: 2 }
.active .node-outline, .active .node-ring { stroke: var(--blue); stroke-width: 3; filter: drop-shadow(0 0 5px #4285ed99) }
.simulated .node-outline, .simulated .node-ring { stroke: var(--green); stroke-width: 3; filter: drop-shadow(0 0 5px #25bd8388) }
.node-label { fill: var(--text); font-size: 18px; font-weight: 700 }
.state-tag { fill: var(--blue); font-size: 14px; letter-spacing: .025em; font-weight: 850 }
.simulated .state-tag { fill: var(--green) }
.empty { color: var(--muted); fill: var(--muted); font-size: 1.15em }
.edge-line, .edge-gap { fill: none; stroke-linecap: round }
.edge-line { stroke: var(--signal); stroke-width: 2.7 }
.edge-gap { stroke: #14253c; stroke-width: 8 }
.edge-badge { fill: var(--signal); stroke: #14253c; stroke-width: 2 }
.signal-letter { fill: #101725; font-size: 12px; font-weight: 900 }
.new-edge { animation: reveal .32s ease-out both }
@keyframes reveal { from { opacity: 0 } to { opacity: 1 } }
.memory-row { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; margin-top: 10px }
.info { padding: 9px 11px; min-width: 0 }
.info p { font-size: .68rem }
.signal-row { display: flex; align-items: center; gap: 5px; min-height: 28px; margin-top: 4px }
.signal-name { color: var(--text); font-size: .81rem; margin-left: 3px }
.question { margin: 12px 0 7px }
.options { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 7px }
button { font: inherit; color: var(--text); cursor: pointer; min-height: 44px }
button:focus-visible { outline: 2px solid #a9cdff; outline-offset: 2px }
button:disabled { opacity: .48; cursor: default }
.option {
  display: flex; justify-content: space-between; align-items: center; text-align: left; gap: 3px;
  background: var(--card); padding: 5px 8px; border: 1px solid #3a526e; border-radius: 9px;
  font-size: .83rem; font-weight: 650;
}
.option[aria-invalid="true"] { border-color: #e6a275 }
.option .pulse { width: 16px; height: 16px; font-size: .53rem; box-shadow: none }
.option .memory { display: inline-flex; gap: 2px; align-items: center }
.icon { color: var(--blue); font-size: 1rem; line-height: 1; margin-right: 3px }
.option.create { grid-column: 1 / -1 }
@media (hover: hover) {
  button:not(:disabled):hover { background-color: #263c57 }
}
.hint-button, .secondary {
  background: transparent; padding: 0 9px; border: 1px solid transparent; border-radius: 8px;
  color: var(--muted); font-size: .82rem;
}
.hint-button { color: #a9cdff; margin-left: -9px }
.hint, .feedback { font-size: .82rem; padding: 6px 9px; border-left: 2px solid var(--blue); background: #172941 }
.feedback { margin-top: 7px; border-color: #e6a275; color: #ffe2cc }
footer { display: flex; justify-content: flex-end; gap: 4px; border-top: 1px solid var(--line); margin-top: 7px; padding-top: 4px }
.complete { padding: 12px; margin-top: 10px; animation: reveal .3s ease }
.complete h2 { color: #77e7bc }
.summary { color: var(--muted); display: flex; flex-wrap: wrap; gap: 3px 14px; font-size: .79rem; margin: 5px 0 9px }
.test-button { background: #1c3b55; border: 1px solid #426f99; border-radius: 8px; padding: 0 12px; font-size: .84rem; font-weight: 700 }
.demo-pulses { display: flex; gap: 6px; margin: 8px 0 }
.demo-pulses .pending { opacity: .42 }
.demo-pulses .arrived { outline: 2px solid white; outline-offset: 2px }
.demo-pulses .shared { outline: 2px dashed white; outline-offset: 2px }
.demo-status { font-size: .81rem; color: var(--muted) }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap }
[hidden] { display: none !important }
@media (max-width: 360px) {
  .option { font-size: .76rem; padding-inline: 5px }
  .option .pulse { width: 14px; height: 14px }
}
@media (prefers-reduced-motion: reduce) {
  progress::-webkit-progress-value { transition: none }
  *, *::before, *::after { animation: none !important; transition: none !important }
}
</style>
</head>
<body>
  <main>
    <header>
      <p class="eyebrow"><span class="beacon" aria-hidden="true"></span> Scientific Discovery</p>
      <h1>Fluorescence Detector</h1>
      <p class="intro">Detect this sequence, including overlapping occurrences.</p>
    </header>

    <section class="signature" aria-label="Required fluorescence signature">
      <span class="eyebrow">Required signature</span>
      <div id="signature"></div>
    </section>

    <section class="diagram-card" aria-labelledby="diagram-title">
      <div class="diagram-heading">
        <h2 id="diagram-title">State diagram</h2>
        <span id="progress-text"></span>
      </div>
      <progress id="progress" max="8" value="0" aria-label="Transitions completed"></progress>
      <svg id="diagram" viewBox="0 0 500 300" role="img"></svg>
    </section>

    <section id="exercise" aria-label="Design the next transition"></section>
    <p id="announcement" class="sr-only" role="status" aria-atomic="true"></p>
    <footer>
      <button id="undo" class="secondary" type="button">↶ &nbsp; Undo</button>
      <button id="restart" class="secondary" type="button">↻ &nbsp; Restart</button>
    </footer>
  </main>

  <script type="application/json" id="activity">/* ACTIVITY */</script>
  <script>const {memories, steps, demo} = JSON.parse(document.querySelector('#activity').textContent);
const exercise = document.querySelector('#exercise');
const diagram = document.querySelector('#diagram');
const undo = document.querySelector('#undo');
const announcement = document.querySelector('#announcement');
const stateNames = ['S0 – Start', 'S1', 'S2', 'S3 – Detected'];
const positions = [[126, 87], [374, 87], [374, 218], [126, 218]];

// Paths follow the fixed state layout. The diagonal bridge marks a crossing without a junction.
const edgeRoutes = {
  '0-1': ['M 161 87 H 337', 250, 71],
  '0-0': ['M 99 66 C 48 10 25 99 90 91', 60, 53],
  '1-1': ['M 401 66 C 452 10 475 99 410 91', 440, 53],
  '1-2': ['M 407 99 C 451 122 451 184 408 205', 443, 152],
  '2-3': ['M 341 207 Q 250 167 167 204', 253, 183],
  '2-0': ['M 342 202 L 158 103', 213, 147],
  '3-1': ['M 160 199 L 342 103', 287, 123, true],
  '3-2': ['M 166 232 Q 250 271 341 232', 250, 249],
};

let step = 0;
let wrongAnswer = null;
let simulationIndex = -1;
let simulationTimer = null;

const color = signal => signal ? 'red' : 'green';
const letter = signal => signal ? 'R' : 'G';
const pulse = (signal, extraClass = '') =>
  `<span class="pulse ${color(signal)} ${extraClass}" role="img" aria-label="${color(signal)} light">${letter(signal)}</span>`;
const memory = state => memories[state].map(signal => pulse(signal)).join('') ||
  '<span class="empty" role="img" aria-label="No matched signals">∅</span>';

document.querySelector('#signature').innerHTML = memories[3]
  .map(signal => pulse(signal)).join('<span aria-hidden="true">→</span>');

function discoveredStates() {
  return step === steps.length ? [0, 1, 2, 3] : steps[step].options;
}

function renderDiagram(animateEdge = false) {
  const edges = steps.slice(0, step);
  const designState = steps[step]?.source;
  const simulationState = simulationIndex >= 0 ? demo[simulationIndex - 1]?.state ?? 0 : null;
  const edgeMarkup = edges.map(({source, destination, signal}, index) => {
    const [path, x, y, bridge] = edgeRoutes[`${source}-${destination}`];
    return `<g class="${color(signal)} ${animateEdge && index === step - 1 ? 'new-edge' : ''}" data-edge="${source}-${destination}">
      <title>S${source} to S${destination} on ${color(signal)} light</title>
      ${bridge ? `<path class="edge-gap" d="${path}"/>` : ''}
      <path class="edge-line" d="${path}" marker-end="url(#arrow-${color(signal)})"/>
      <circle class="edge-badge" cx="${x}" cy="${y}" r="11"/>
      <text class="signal-letter" x="${x}" y="${y}">${letter(signal)}</text>
    </g>`;
  }).join('');
  const nodes = discoveredStates().map(state => {
    const [x, y] = positions[state];
    const active = state === designState;
    const simulated = state === simulationState;
    const dots = memories[state].map((signal, index, list) => {
      const offset = (index - (list.length - 1) / 2) * 19;
      return `<circle class="${color(signal)}" fill="var(--signal)" cx="${offset}" cy="0" r="8.5"/>
        <text class="signal-letter" x="${offset}" y="0">${letter(signal)}</text>`;
    }).join('');
    return `<g transform="translate(${x} ${y})" class="node ${active ? 'active' : ''} ${simulated ? 'simulated' : ''}" data-state="${state}">
      ${state === 3 ? '<circle class="node-ring" r="38"/>' : ''}
      <circle class="node-outline" r="33"/>
      ${dots || '<text class="empty" x="0" y="0">∅</text>'}
      <text class="node-label" x="0" y="47">${stateNames[state]}</text>
      ${active || simulated ? `<text class="state-tag" x="0" y="-49">${active ? 'CURRENT STATE' : 'TEST STATE'}</text>` : ''}
    </g>`;
  }).join('');
  const stateDescription = discoveredStates().map(state =>
    `${stateNames[state]} remembers ${memories[state].map(color).join(', ') || 'no pulses'}`);
  const edgeDescription = edges.map(({source, destination, signal}) =>
    `S${source} to S${destination} on ${color(signal)}`);
  diagram.setAttribute('aria-label', [
    ...stateDescription,
    ...edgeDescription,
    designState !== undefined ? `Current state S${designState}` : '',
    simulationState !== null ? `Test state S${simulationState}` : '',
  ].filter(Boolean).join('. '));
  diagram.innerHTML = `<defs>${['red', 'green'].map(name =>
    `<marker id="arrow-${name}" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path fill="var(--${name})" d="M 0 0 L 10 5 L 0 10 Z"/>
    </marker>`).join('')}</defs>${edgeMarkup}${nodes}`;
}

function renderQuestion() {
  const {source, signal, options, creates, hint} = steps[step];
  exercise.innerHTML = `
    <div class="memory-row">
      <div class="info"><p class="eyebrow">Current memory · S${source}</p>
        <div class="signal-row">${memory(source)}</div></div>
      <div class="info"><p class="eyebrow">New incoming signal</p>
        <div class="signal-row">${pulse(signal)}<span class="signal-name">${signal ? 'Red' : 'Green'} light</span></div></div>
    </div>
    <h2 class="question" tabindex="-1">Where should the arrow go?</h2>
    <div class="options">
      ${options.map(state => `<button type="button" class="option" data-answer="${state}">
        <span><span class="icon" aria-hidden="true">${state === source ? '↺' : '→'}</span>${state === source ? 'Stay in' : 'Go to'} S${state}</span>
        <span class="memory">${memory(state)}</span></button>`).join('')}
      ${creates ? '<button type="button" class="option create" data-answer="new"><span><span class="icon" aria-hidden="true">＋</span>Create a new state</span></button>' : ''}
    </div>
    <p class="feedback" role="status" hidden></p>
    <button class="hint-button" type="button" aria-controls="hint" aria-expanded="false">Need a hint?</button>
    <p class="hint" id="hint" hidden>${hint}</p>`;
}

function renderComplete() {
  exercise.innerHTML = `
    <div class="complete">
      <h2 tabindex="-1">Detector successfully designed!</h2>
      <p class="summary"><span>4 states</span><span>8 transitions</span><span>Overlapping detection supported</span></p>
      <button class="test-button" type="button">Test detector</button>
      <div class="demo" hidden>
        <div class="demo-pulses"></div>
        <p class="demo-status" role="status" aria-atomic="true"></p>
      </div>
    </div>`;
}

function render(animateEdge = false, focusHeading = false) {
  document.querySelector('#progress').value = step;
  document.querySelector('#progress-text').textContent = `${step} / ${steps.length} transitions`;
  undo.disabled = step === 0;
  renderDiagram(animateEdge);
  if (step === steps.length) renderComplete();
  else renderQuestion();
  if (focusHeading) exercise.querySelector('h2').focus({preventScroll: true});
}

function submitAnswer(button) {
  const question = steps[step];
  const answer = button.dataset.answer;
  const correct = question.creates ? 'new' : String(question.destination);
  if (answer !== correct) {
    wrongAnswer?.removeAttribute('aria-invalid');
    wrongAnswer = button;
    button.setAttribute('aria-invalid', 'true');
    const feedback = exercise.querySelector('.feedback');
    feedback.hidden = false;
    feedback.textContent = 'Not quite. Think about which part of the required signature is still matched.';
    return;
  }
  wrongAnswer = null;
  step += 1;
  render(true, true);
  announcement.textContent = step === steps.length
    ? 'All eight transitions completed.'
    : `Transition ${step} added. Current state S${steps[step].source}, incoming ${color(steps[step].signal)} light.`;
}

function stopDemo() {
  clearTimeout(simulationTimer);
  simulationTimer = null;
  simulationIndex = -1;
}

function runDemo(button) {
  stopDemo();
  const panel = exercise.querySelector('.demo');
  const pulses = panel.querySelector('.demo-pulses');
  const status = panel.querySelector('.demo-status');
  panel.hidden = false;
  button.textContent = 'Testing…';
  button.disabled = true;
  simulationIndex = 0;
  let detections = 0;

  function advance() {
    const pulseIndex = simulationIndex - 1;
    const finished = pulseIndex === demo.length;
    const arrived = demo[pulseIndex];
    if (arrived?.detected) detections += 1;
    pulses.innerHTML = demo.map(({signal}, index) => {
      const style = finished && index === 2 ? 'shared'
        : index === pulseIndex ? 'arrived'
        : index > pulseIndex ? 'pending' : '';
      return pulse(signal, style);
    }).join('');
    if (finished) {
      status.textContent = `${detections} detections. The middle red pulse belongs to both matches.`;
      button.textContent = 'Test again';
      button.disabled = false;
      stopDemo();
    } else {
      status.textContent = arrived
        ? `Test pulse ${simulationIndex} of ${demo.length} · S${arrived.state} · ${detections} ${detections === 1 ? 'detection' : 'detections'}`
        : 'Detector test · starting in S0';
      simulationTimer = setTimeout(() => {
        simulationIndex += 1;
        advance();
      }, 620);
    }
    renderDiagram();
  }
  advance();
}

exercise.addEventListener('click', event => {
  const button = event.target.closest('button');
  if (!button) return;
  if (button.hasAttribute('data-answer')) submitAnswer(button);
  if (button.classList.contains('hint-button')) {
    const hint = exercise.querySelector('#hint');
    hint.hidden = !hint.hidden;
    button.setAttribute('aria-expanded', String(!hint.hidden));
    button.textContent = hint.hidden ? 'Need a hint?' : 'Hide hint';
  }
  if (button.classList.contains('test-button')) runDemo(button);
});

function restore(targetStep) {
  stopDemo();
  wrongAnswer = null;
  step = targetStep;
  render(false, true);
  announcement.textContent = `${step} of ${steps.length} transitions completed. Current state S${steps[step].source}.`;
}

undo.addEventListener('click', () => restore(step - 1));
document.querySelector('#restart').addEventListener('click', () => restore(0));
render();

// Streamlit's HTML iframe is same-origin. Let the outer page handle scrolling.
const main = document.querySelector('main');
const signature = document.querySelector('.signature');
const hostFrame = window.frameElement;
const scroller = hostFrame?.closest('[data-testid="stMain"]');

function pinSignature() {
  if (!scroller) return;
  const top = scroller.getBoundingClientRect().top - hostFrame.getBoundingClientRect().top;
  const offset = Math.max(0, top - signature.offsetTop);
  const limit = main.clientHeight - signature.offsetTop - signature.offsetHeight;
  signature.style.transform = `translateY(${Math.min(offset, limit)}px)`;
}

new ResizeObserver(() => {
  if (hostFrame) hostFrame.style.height = `${Math.ceil(main.getBoundingClientRect().height) + 2}px`;
  pinSignature();
}).observe(main);

scroller?.addEventListener('scroll', pinSignature, {passive: true});
window.addEventListener('pagehide', () => scroller?.removeEventListener('scroll', pinSignature));
</script>
</body>
</html>
"""

st.set_page_config(**PAGE_CONFIG)
st.markdown(PAGE_CSS, unsafe_allow_html=True)
activity_json = json.dumps(activity_data()).replace("<", "\\u003c")
html(DOCUMENT.replace("/* ACTIVITY */", activity_json), height=900, scrolling=False)
