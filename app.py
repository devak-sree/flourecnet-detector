"""Fluorescence Detector — Guided Exercise III."""

import streamlit as st

st.set_page_config(
    page_title="Fluorescence Detector",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    .stApp, [data-testid="stHeader"] {
        background: #0E1725;
    }

    [data-testid="stMainBlockContainer"],
    .block-container {
        max-width: 1220px;
        padding: 3.6rem 12px 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

exercise = r"""
<!DOCTYPE html>
<html lang="en">

<head>
<meta charset="UTF-8">
<meta name="viewport"
      content="width=device-width, initial-scale=1.0">

<style>

* {
    box-sizing: border-box;
}

:root {
    --background: #0E1725;
    --panel: #152538;
    --edge: #30485D;
    --ink: #E0EDF5;
    --dim: #A6BDD0;
    --mint: #8AE1D2;
    --R: #F36D7D;
    --G: #46D3A0;
    --gold: #E6B66E;
}

body {
    margin: 0 auto;
    max-width: 1180px;
    background: var(--background);
    color: var(--ink);
    font-family: system-ui, -apple-system, sans-serif;
    font-size: 15px;
    line-height: 1.4;
}

header,
.row,
.pair,
button,
.dots,
.strip,
.choice {
    display: flex;
    align-items: center;
    gap: 12px;
}

header,
.row {
    justify-content: space-between;
}

header {
    margin: 6px 0 15px;
}

small,
.tag {
    font-size: 11px;
    font-weight: 700;
    line-height: 1.4;
    letter-spacing: 1.35px;
    text-transform: uppercase;
    color: var(--dim);
}

small,
strong {
    color: var(--mint);
}

h1,
h2,
p {
    margin: 0;
}

h1 {
    font-size: clamp(23px, 3vw, 31px);
    letter-spacing: -1px;
    font-weight: 700;
}

h2 {
    font-size: 20px;
    letter-spacing: -0.4px;
}

p {
    color: var(--dim);
    margin: 4px 0 12px;
}

button {
    color: inherit;
    background: #101E30;
    border: 1px solid #425D74;
    padding: 9px 16px;
    font: 600 14px system-ui;
    border-radius: 9px;
    cursor: pointer;
    justify-content: center;
    transition:
        background 0.18s,
        border-color 0.18s,
        transform 0.18s;
}

button:hover:enabled,
button:focus-visible,
.right {
    border-color: var(--mint);
    background: #193B42;
}

button:hover:enabled {
    transform: translateY(-2px);
}

button:disabled {
    cursor: default;
}

button.wrong {
    border-color: var(--R);
    background: #382631;
}

button.right {
    border-color: var(--mint);
    background: #193B42;
    box-shadow: inset 0 0 0 1px var(--mint);
}

section,
.strip {
    background: var(--panel);
    border: 1px solid var(--edge);
    border-radius: 14px;
    padding: 18px 20px;
}

/* ---------------------------
   SIGNAL VISUALIZATION
---------------------------- */

.strip {
    gap: 0;
    margin-bottom: 14px;
    padding: 14px 0;
}

.strip > div {
    flex: 1;
    padding: 0 24px;
}

.strip > div + div {
    border-left: 1px solid var(--edge);
}

.strip > div:last-child {
    flex: 1.25;
}

.dots {
    gap: 9px;
    min-height: 32px;
    margin-top: 5px;
}

.dot {
    display: inline-grid;
    place-items: center;
    width: 24px;
    height: 24px;
    flex-shrink: 0;
    border-radius: 50%;
    background: var(--color);
    color: #091725;
    font: bold 13px system-ui;
}

.new {
    outline: 2px solid var(--gold);
    outline-offset: 3px;
    box-shadow: 0 0 11px #E6B66E77;
}

@keyframes fade {
    from {
        opacity: 1;
    }

    to {
        opacity: 0.24;
    }
}

.lost {
    animation: fade 0.65s forwards;
}

.kept {
    box-shadow:
        0 0 0 2px var(--panel),
        0 0 0 3px var(--mint);
}

.future {
    opacity: 0.30;
}

/* ---------------------------
   MAIN WORKSPACE
---------------------------- */

main {
    display: grid;
    grid-template-columns: 56fr 44fr;
    gap: 14px;
}

section {
    min-width: 0;
}

.map {
    display: flex;
    flex-direction: column;
}

svg {
    display: block;
    width: 100%;
    height: 345px;
    margin: auto;
}

.track {
    display: flex;
    gap: 4px;
    margin-top: 12px;
}

.track i {
    height: 4px;
    flex: 1;
    background: var(--edge);
    border-radius: 3px;
    transition: background 0.3s;
}

.track .done {
    background: var(--mint);
}

.legend {
    display: flex;
    gap: 18px;
    justify-content: center;
    font-size: 13px;
    color: var(--dim);
}

.legend b {
    font-weight: 500;
}

.legend b::before {
    content: "";
    display: inline-block;
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: var(--color);
    margin-right: 6px;
}

/* ---------------------------
   ANSWER CARDS
---------------------------- */

.grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin: 14px 0;
}

.choice {
    justify-content: flex-start;
    padding: 8px 12px;
    font-size: 17px;
}

.mini {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 3px;
    width: 44px;
    height: 44px;
    flex-shrink: 0;
    border-radius: 50%;
    border: 1.5px solid #91AFC8;
}

.mini i {
    width: 8px;
    height: 8px;
    background: var(--color);
    border-radius: 50%;
}

.double {
    outline: 1px solid #91AFC8;
    outline-offset: 3px;
}

.choice small {
    margin-left: auto;
    font-size: 10px;
}

/* ---------------------------
   VISUAL EXPLANATIONS
---------------------------- */

.note {
    border-top: 1px solid var(--edge);
    padding-top: 12px;
    font-size: 14px;
}

.compare {
    display: grid;
    grid-template-columns: 85px repeat(4, 28px);
    gap: 5px;
    align-items: center;
    justify-items: center;
    margin: 0 0 9px;
    color: var(--dim);
}

.compare span {
    justify-self: start;
}

.compare .dot {
    width: 20px;
    height: 20px;
    font-size: 11px;
}

.mismatch {
    color: var(--R);
    border-bottom: 2px solid var(--R);
}

.match {
    color: var(--mint);
}

.endings {
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
    margin: 6px 0;
}

.endings span {
    padding: 4px 7px;
    background: #0E1B2B;
    border: 1px solid var(--edge);
    border-radius: 5px;
    font-size: 13px;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(3px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.feedback {
    animation: appear 0.25s ease-out;
}

.feedback-error {
    color: var(--R);
}

/* ---------------------------
   VERIFICATION
---------------------------- */

.stats {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin: 20px 0;
}

.stats > div {
    background: #101E30;
    border: 1px solid var(--edge);
    border-radius: 9px;
    padding: 10px;
}

.stats strong {
    display: block;
    font-size: 26px;
    margin-top: 3px;
}

.overlap {
    display: grid;
    grid-template-columns: repeat(5, 38px);
    gap: 6px 0;
    margin: 20px 0;
    text-align: center;
}

.band {
    border: 1px solid var(--mint);
    background: #193B42;
    border-radius: 6px;
    color: var(--mint);
    font-size: 13px;
    padding: 3px;
}

.success {
    color: var(--mint);
}

/* ---------------------------
   RESPONSIVE LAYOUT
---------------------------- */

@media (max-width: 850px) {

    main {
        grid-template-columns: 1fr;
    }

    .strip {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px 0;
    }

    .strip > div {
        padding: 0 12px;
    }

    .strip > div:nth-child(3) {
        border: 0;
    }

    svg {
        height: auto;
        max-height: 345px;
    }

    section {
        padding: 14px;
    }

    .choice {
        padding: 8px;
        gap: 8px;
    }

    small,
    .tag {
        font-size: 10px;
        letter-spacing: 0.7px;
    }

    .legend {
        gap: 10px;
    }

    header button {
        padding: 8px;
    }

    .dots {
        gap: 7px;
    }

    .dot {
        width: 21px;
        height: 21px;
    }

    .stats > div {
        padding: 7px;
    }

    .choice small {
        font-size: 9px;
        letter-spacing: 0;
    }
}

@media (prefers-reduced-motion: reduce) {

    * {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}

</style>
</head>

<body>

<!-- HEADER -->

<header>

    <div>
        <small>
            Scientific Discovery · Guided Exercise III
        </small>

        <h1>Fluorescence Detector</h1>
    </div>

    <button id="reset">
        ↺ Reset
    </button>

</header>


<!-- SIGNAL STRIP -->

<div id="signals" class="strip"></div>


<!-- MAIN WORKSPACE -->

<main>

    <!-- LEFT PANEL -->

    <section class="map">

        <div class="row">

            <h2>State diagram</h2>

            <strong id="progress">
                0 / 8 transitions
            </strong>

        </div>

        <div class="track" id="track"></div>

        <div id="diagram"
             style="margin:auto 0">
        </div>

        <div class="legend">

            <b style="--color:var(--R)">
                Red
            </b>

            <b style="--color:var(--G)">
                Green
            </b>

            <b style="--color:var(--mint)">
                Active state
            </b>

        </div>

    </section>


    <!-- RIGHT PANEL -->

    <section id="panel" aria-live="polite">
    </section>

</main>


<script>

/* =========================================
   1. DETECTOR CONFIGURATION
========================================= */

const $ = id => document.getElementById(id);

const memory = [
    "",
    "R",
    "RG",
    "RGR"
];

const lessons = [
    "0R",
    "1G",
    "2R",
    "3G",
    "2G",
    "0G",
    "1R",
    "3R"
];

/*
    Moore State Machine

    State    Red    Green    Output
    S0       S1     S0       0
    S1       S1     S2       0
    S2       S3     S0       0
    S3       S1     S2       1
*/

const target = {

    "0R": 1,
    "0G": 0,

    "1R": 1,
    "1G": 2,

    "2R": 3,
    "2G": 0,

    "3R": 1,
    "3G": 2

};

const stream = "RGRGR";

const difficult = [
    "2G",
    "3G",
    "1R",
    "3R"
];


/* =========================================
   2. EDUCATIONAL EXPLANATIONS
========================================= */

const reasons = {

    "0R":
        "Red matches the first signal. Keep R.",

    "1G":
        "RG matches the first two signals. " +
        "One more Red completes the pattern.",

    "2R":
        "RGR is complete. The detector enters S3 " +
        "and produces output 1.",

    "3G":
        "The previous pattern has been detected. " +
        "The last two signals form RG, which can " +
        "begin another RGR pattern.",

    "2G":
        "Neither G nor GG can begin the required " +
        "pattern. No useful signals remain. " +
        "Wait for a new Red.",

    "0G":
        "Green cannot start RGR. No useful signal " +
        "has been received yet.",

    "1R":
        "The latest Red can begin a new RGR pattern. " +
        "The previous Red is no longer needed.",

    "3R":
        "The previous pattern is complete. " +
        "The newest Red begins another possible pattern."

};


/* =========================================
   3. APPLICATION STATE
========================================= */

let built;
let timer;
let locked;
let state;
let position;
let hits;

const color = c => "var(--" + c + ")";


/* =========================================
   4. SIGNAL CIRCLES
========================================= */

function dot(c, cls = "") {

    return `
        <i
            class="dot ${cls}"
            style="--color:${color(c)}"
        >
            ${c}
        </i>
    `;

}


function dots(
    sequence,
    newAt = -1,
    keep = null,
    future = sequence.length
) {

    let content = "";

    [...sequence].forEach((c, i) => {

        let classes = [];

        if (i === newAt) {
            classes.push("new");
        }

        if (i >= future) {

            classes.push("future");

        } else if (keep !== null) {

            if (i < future - keep) {

                classes.push("lost");

            } else if (i !== newAt) {

                classes.push("kept");

            }
        }

        content += dot(c, classes.join(" "));

    });

    if (sequence.length === 0) {

        content = `
            <span style="color:var(--dim)">
                Empty
            </span>
        `;

    }

    return `
        <div class="dots">
            ${content}
        </div>
    `;

}


function strip(items) {

    $("signals").innerHTML = items.map(
        ([name, value]) => `

            <div>

                <div class="tag">
                    ${name}
                </div>

                ${value}

            </div>

        `
    ).join("");

}


/* =========================================
   5. STATE DIAGRAM GEOMETRY
========================================= */

/*
        S0 ---------------- S1
         |                  |
         |                  |
         |                  |
        S3 ---------------- S2
*/

const points = [

    [125, 83],
    [395, 83],
    [395, 281],
    [125, 281]

];


/*
    Eight independent transition paths.
*/

const paths = {

    // S0 to S1
    "0R": "M177 83 H343",

    // S1 to S2
    "1G": "M395 135 V229",

    // S2 to S3
    "2R": "M343 266 H177",

    // S3 to S2
    "3G": "M177 296 H343",

    // S2 to S0
    "2G": "M353 250 L167 114",

    // S3 to S1
    "3R": "M167 250 L353 114",

    // S0 self-loop
    "0G": "M88 46 C-5 -14 -5 180 81 111",

    // S1 self-loop
    "1R": "M432 46 C525 -14 525 180 439 111"

};


/* =========================================
   6. DRAW STATE MACHINE
========================================= */

function draw(active, edge = null) {

    const n = built.size;

    $("progress").textContent =
        n + " / 8 transitions";


    // Progress indicator

    $("track").innerHTML = lessons.map(
        (_, i) => `

            <i class="${i < n ? "done" : ""}"></i>

        `
    ).join("");


    // SVG container

    let svg = `

        <svg
            viewBox="0 0 520 350"
            role="img"
            aria-label="State diagram. Active state S${active}"
        >

        <defs>

    `;


    // Red and Green arrowheads

    for (const c of "RG") {

        svg += `

            <marker
                id="${c}"
                markerWidth="12"
                markerHeight="12"
                refX="11"
                refY="6"
                orient="auto"
                markerUnits="userSpaceOnUse"
            >

                <path
                    d="M0 0 L12 6 L0 12Z"
                    fill="${color(c)}"
                />

            </marker>

        `;

    }

    svg += "</defs>";


    // Draw the highlighted edge last

    const orderedEdges = [...built.keys()].sort(
        (a, b) => (a === edge) - (b === edge)
    );


    // Constructed transitions only

    for (const k of orderedEdges) {

        const c = k[1];

        const highlighted = k === edge;

        const width = highlighted ? 5 : 2.6;

        const opacity =
            !edge || highlighted ? 1 : 0.64;

        svg += `

            <path
                d="${paths[k]}"
                fill="none"
                stroke="${color(c)}"
                stroke-width="${width}"
                stroke-linecap="round"
                opacity="${opacity}"
                marker-end="url(#${c})"
            >

                <title>
                    S${k[0]} +
                    ${c === "R" ? "Red" : "Green"}
                    → S${built.get(k)}
                </title>

            </path>

        `;

    }


    // Only display states that have been created

    const visibleStates = new Set([
        0,
        ...built.values()
    ]);


    for (const i of visibleStates) {

        const [x, y] = points[i];

        const sequence = memory[i];

        const isActive = i === active;

        const strokeColor =
            isActive ? "#8AE1D2" : "#7798B3";

        const fillColor =
            isActive ? "#194348" : "#101E30";


        svg += `

            <g
                transform="translate(${x} ${y})"
                text-anchor="middle"
                fill="#E0EDF5"
                stroke="${strokeColor}"
            >

        `;


        // Circular state

        svg += `

            <circle
                r="45"
                fill="${fillColor}"
                stroke-width="${isActive ? 3 : 2}"
            />

        `;


        // Double circle for detection state

        if (i === 3) {

            svg += `

                <circle
                    r="39"
                    fill="none"
                    stroke-width="1.5"
                />

            `;

        }


        // State identifier

        svg += `

            <text
                stroke="none"
                y="${i === 0 ? 7 : -2}"
                font-size="21"
                font-weight="650"
            >
                S${i}
            </text>

        `;


        // Memory signal circles inside the node

        [...sequence].forEach((c, j) => {

            const cx =
                (j - (sequence.length - 1) / 2) * 17;

            svg += `

                <circle
                    stroke="none"
                    cy="16"
                    cx="${cx}"
                    r="6.5"
                    fill="${color(c)}"
                />

            `;

        });


        svg += "</g>";

    }


    svg += "</svg>";

    $("diagram").innerHTML = svg;

}


/* =========================================
   7. PATTERN COMPARISON
========================================= */

function compare(sequence, k, answered, correct) {

    function comparisonRow(label, signals) {

        let html = `<span>${label}</span>`;

        [...signals].forEach((c, i) => {

            const isNew =
                label === "Combined" &&
                i === signals.length - 1;

            html += dot(c, isNew ? "new" : "");

        });

        html += "<b></b>".repeat(
            4 - signals.length
        );

        return html;

    }


    let result = `

        <div class="compare">

            ${comparisonRow("Required", "RGR")}

            ${comparisonRow("Combined", sequence)}

    `;


    // Special comparison for RGG

    if (k === "2G") {

        result += `

            <span>Match</span>

            <b class="match">✓</b>

            <b class="match">✓</b>

            <b class="mismatch">×</b>

            <b></b>

        `;

    }

    result += "</div>";


    // Guidance before answering

    if (!answered) {

        const hints = {

            "2G":
                "Check the last three, two and one " +
                "signals. Can any of these endings " +
                "start RGR?",

            "3G":
                "The first RGR is complete. " +
                "Can its final Red also start " +
                "the next match?",

            "1R":
                "Which Red could still be followed " +
                "by Green?",

            "3R":
                "The first RGR is complete. " +
                "Which Red could start another match?"

        };

        result += `

            <div style="color:var(--dim)">

                ${
                    hints[k] ||
                    "Find the longest ending that " +
                    "matches the start of RGR."
                }

            </div>

        `;

        return result;

    }


    /* -------------------------------------
       CASE A: RG + GREEN = RGG
    ------------------------------------- */

    if (k === "2G") {

        result += `

            <div class="endings">

                <span>RGG ≠ RGR</span>

                <span>GG ≠ RG</span>

                <span>G ≠ R</span>

            </div>

        `;

    }


    /* -------------------------------------
       CASE B: RGR + GREEN = RGRG
    ------------------------------------- */

    if (k === "3G") {

        result += `

            <div
                class="overlap"
                style="margin:5px 0 9px"
            >

                <div>${dot("R")}</div>

                <div>${dot("G")}</div>

                <div>${dot("R", "kept")}</div>

                <div>${dot("G", "new")}</div>

                <div></div>

                <div
                    class="band"
                    style="grid-column:1/4"
                >
                    Detected
                </div>

                <div
                    class="band"
                    style="grid-column:3/5"
                >
                    Keep RG
                </div>

            </div>

        `;

    }


    /* -------------------------------------
       CASE C: R + RED = RR
    ------------------------------------- */

    if (k === "1R") {

        result += `

            <div class="endings">

                <span>RR ≠ RG</span>

                <span>Keep the newest R</span>

            </div>

        `;

    }


    /* -------------------------------------
       CASE D: RGR + RED = RGRR
    ------------------------------------- */

    if (k === "3R") {

        result += `

            <div class="endings">

                <span>RGR completed</span>

                <span>New beginning: R</span>

            </div>

        `;

    }


    // Answer feedback

    const feedbackTitle = correct
        ? '<strong>Correct. </strong>'
        : '<strong class="feedback-error">Try again. </strong>';


    result += `

        <div class="feedback">

            ${feedbackTitle}

            ${reasons[k]}

        </div>

    `;

    return result;

}


/* =========================================
   8. QUESTION PANEL
========================================= */

function question(k, choice = null) {

    const from = Number(k[0]);

    const c = k[1];

    const sequence = memory[from] + c;

    const destination = target[k];

    const correct = choice === destination;


    // Display independent transition scenario

    strip([

        [
            "Required signature",
            dots("RGR")
        ],

        [
            "S" + from + " · Previous memory",
            dots(memory[from])
        ],

        [
            "New signal",
            dots(c, 0)
        ],

        [
            "Combined sequence",
            dots(
                sequence,
                sequence.length - 1,
                correct
                    ? memory[destination].length
                    : null
            )
        ]

    ]);


    // Highlight the correct active state

    draw(
        correct ? destination : from,
        correct ? k : null
    );


    // Available states

    const known = new Set([
        0,
        ...built.values()
    ]);


    // Create selectable state cards

    const cards = memory.map((signals, i) => {

        // Allow creation of one new state at a time

        if (i > known.size) {
            return "";
        }

        let className = "choice";

        if (choice === i) {

            className += correct
                ? " right"
                : " wrong";

        }


        const miniSignals = [...signals].map(

            value => `

                <i
                    style="--color:${color(value)}"
                ></i>

            `

        ).join("");


        const createLabel = known.has(i)
            ? ""
            : "<small>Create</small>";


        return `

            <button

                data-id="${i}"

                class="${className}"

                ${correct ? "disabled" : ""}

                aria-label="S${i}, ${signals || "empty"}"

            >

                <span
                    class="mini ${i === 3 ? "double" : ""}"
                >

                    ${miniSignals || "∅"}

                </span>

                S${i}

                ${createLabel}

            </button>

        `;

    }).join("");


    // Render question

    $("panel").innerHTML = `

        <h2>
            Which state should come next?
        </h2>

        <p>
            Keep the ending that matches the
            beginning of the required pattern.
        </p>

        <div class="grid">

            ${cards}

        </div>

        <div class="note">

            ${
                compare(
                    sequence,
                    k,
                    choice !== null,
                    correct
                )
            }

        </div>

    `;

}


/* =========================================
   9. ANSWER HANDLING
========================================= */

$("panel").onclick = event => {

    const button = event.target.closest("button");

    if (!button || locked || event.detail > 1) {
        return;
    }


    // Repeat verification

    if (button.id === "again") {

        verify();

        return;

    }


    const k = lessons[built.size];

    const selected = Number(button.dataset.id);


    // Incorrect response

    if (selected !== target[k]) {

        question(k, selected);

        return;

    }


    // Correct response

    locked = true;


    // Add transition only after a correct answer

    built.set(k, selected);


    // Show animation and explanation

    question(k, selected);


    // Give difficult transitions more reading time

    const delay = difficult.includes(k)
        ? 3950
        : 1850;


    clearTimeout(timer);

    timer = setTimeout(() => {

        if (built.size === 8) {

            verify();

            return;

        }

        locked = false;

        question(lessons[built.size]);

    }, delay);

};


/* =========================================
   10. MOORE MACHINE EXECUTION
========================================= */

function step(machine, previous, signal) {

    const key = previous + signal;

    const next = machine.get(key);

    if (next === undefined) {

        throw new Error(
            "Missing transition " + key
        );

    }

    return {

        key: key,

        next: next,

        output: Number(next === 3)

    };

}


/* =========================================
   11. AUTOMATIC VERIFICATION
========================================= */

function verify() {

    clearTimeout(timer);

    locked = true;

    state = 0;

    position = 0;

    hits = [];


    // Start the actual constructed detector

    transmit();

}


/* =========================================
   12. TRANSMIT ONE SIGNAL
========================================= */

function transmit() {

    const signal = stream[position];


    // Execute the transition built by the learner

    const result = step(
        built,
        state,
        signal
    );

    const key = result.key;

    const output = result.output;


    // Update active state and signal position

    state = result.next;

    position++;


    // Record actual detections

    if (output === 1) {

        hits.push(position);

    }


    const end = position === stream.length;


    // Continuous verification signal stream

    strip([

        [
            "Required signature",
            dots("RGR")
        ],

        [
            "Useful memory",
            dots(memory[state])
        ],

        [
            "New signal",
            dots(signal, 0)
        ],

        [
            "Signal stream",
            dots(
                stream,
                position - 1,
                null,
                position
            )
        ]

    ]);


    // Highlight the active transition and state

    draw(state, key);


    // Identify overlapping detections

    const overlap = hits.some(

        (value, i) =>
            i > 0 &&
            value - hits[i - 1] === 2

    );


    const success =
        end &&
        overlap &&
        output === 1 &&
        hits.length === 2;


    // Statistics

    const stats = [

        ["State", "S" + state],

        ["Output", output],

        ["Detections", hits.length]

    ].map(

        ([name, value]) => `

            <div>

                <div class="tag">
                    ${name}
                </div>

                <strong>
                    ${value}
                </strong>

            </div>

        `

    ).join("");


    // Continuous received signals

    const signalDisplay = [...stream].map(

        (value, i) => {

            let cls = "";

            if (i >= position) {

                cls = "future";

            } else if (overlap && i === 2) {

                cls = "kept";

            }

            return `

                <div>
                    ${dot(value, cls)}
                </div>

            `;

        }

    ).join("");


    // Detection bands generated from actual hits

    const detectionBands = hits.map(

        (value, i) => `

            <div

                class="band"

                style="
                    grid-row:${i + 2};
                    grid-column:${value - 2} / span 3;
                "

            >

                Signals ${value - 2}–${value}

            </div>

        `

    ).join("");


    // Context-sensitive verification explanation

    let explanation = "";

    if (overlap) {

        explanation =
            "The middle Red (signal 3) ends the " +
            "first RGR and starts the second. " +
            "It belongs to both detections.";

    } else if (output === 1) {

        explanation =
            "RGR detected. Its last Red can start " +
            "another match.";

    } else {

        explanation =
            "S" + key[0] +
            " + " +
            (signal === "R" ? "Red" : "Green") +
            " → S" + state +
            ". Output is 1 only in S3.";

    }


    // Verification heading

    let heading = "Testing the detector";

    if (success) {

        heading = "Detector successfully designed!";

    } else if (end) {

        heading = "Verification finished";

    }


    // Render verification panel

    $("panel").innerHTML = `

        <small>
            Verification · ${position} / ${stream.length}
        </small>

        <h2 class="${success ? "success" : ""}">

            ${heading}

        </h2>

        <div class="stats">

            ${stats}

        </div>

        <div class="note">

            Overlapping detections

        </div>

        <div class="overlap">

            ${signalDisplay}

            ${detectionBands}

        </div>

        <p>

            ${explanation}

        </p>

        ${
            end
                ? '<button id="again">↻ Test Again</button>'
                : ""
        }

    `;


    // Continue transmitting automatically

    if (end) {

        locked = false;

    } else {

        timer = setTimeout(
            transmit,
            1450
        );

    }

}


/* =========================================
   13. RESET EXERCISE
========================================= */

function reset() {

    // Cancel automatic progression or verification

    clearTimeout(timer);

    timer = null;


    // Remove constructed transitions

    built = new Map();


    // Restore initial state

    locked = false;

    state = 0;

    position = 0;

    hits = [];


    // Display the first question

    question(lessons[0]);

}


/* =========================================
   14. AUTOMATED LOGIC TESTS
========================================= */

function runLogicTests() {

    const testMachine = new Map(
        Object.entries(target)
    );

    const tests = [

        ["RGR", 1],

        ["RGG", 0],

        ["RRGR", 1],

        ["RGRGR", 2],

        ["RGRRGR", 2],

        ["GGG", 0]

    ];


    for (const [sequence, expected] of tests) {

        let current = 0;

        let detections = 0;


        for (const signal of sequence) {

            const result = step(
                testMachine,
                current,
                signal
            );

            current = result.next;

            detections += result.output;

        }


        console.assert(

            detections === expected,

            `Test failed for ${sequence}. ` +
            `Expected ${expected}, ` +
            `received ${detections}.`

        );

    }

}


/* =========================================
   15. INITIALIZE APPLICATION
========================================= */

$("reset").onclick = reset;

runLogicTests();

reset();

</script>

</body>
</html>
"""


# -----------------------------------------
# DISPLAY APPLICATION IN STREAMLIT
# -----------------------------------------

# Current Streamlit versions
if hasattr(st, "iframe"):

    st.iframe(
        exercise,
        height="content",
    )

# Compatibility with older Streamlit versions
else:

    from streamlit.components.v1 import html

    html(
        exercise,
        height=700,
        scrolling=True,
    )
