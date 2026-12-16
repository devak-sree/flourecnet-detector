import streamlit as st

st.set_page_config(
    page_title="Fluorescence Detector",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>

    .stApp,
    [data-testid="stHeader"] {
        background: #0E1725;
    }

    .block-container {
        max-width: 1224px;
        padding: 3.6rem 12px 0;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


page = r"""
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">

<meta name="viewport"
      content="width=device-width, initial-scale=1.0">

<style>

/* =========================================
   1. SCIENTIFIC DARK THEME
========================================= */

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #0E1725;
    color: #E0EDF5;

    font-family:
        system-ui,
        -apple-system,
        BlinkMacSystemFont,
        sans-serif;

    font-size: 14px;
    line-height: 1.4;

    --R: #F36D7D;
    --G: #46D3A0;
    --a: #8AE1D2;
    --b: #30485D;
    --d: #9BB2C6;
    --gold: #E6B66E;
    --blue: #78AAFF;
    --panel: #152538;
}


/* =========================================
   2. GENERAL LAYOUT
========================================= */

header,
footer,
.row,
#strip,
.dots,
button,
.node {
    display: flex;
    align-items: center;
    gap: 8px;
}

header,
footer,
.row,
#strip {
    justify-content: space-between;
}

small,
label {
    display: block;
    color: var(--d);
    font-size: 11px;
    letter-spacing: 1px;
    text-transform: uppercase;
}

small,
strong {
    color: var(--a);
}

h1,
h2,
p {
    margin: 0;
}

h1 {
    font-size: 26px;
    letter-spacing: -0.7px;
    font-weight: 700;
}

h2 {
    font-size: 16px;
    font-weight: 650;
}

p {
    margin: 5px 0 10px;
    color: #BED0DE;
}

section,
#strip {
    background: var(--panel);
    border: 1px solid var(--b);
    border-radius: 12px;
    padding: 12px;
}

section {
    min-width: 0;
}


/* =========================================
   3. SIGNAL INFORMATION STRIP
========================================= */

#strip {
    margin: 10px 0;
    padding: 10px 16px;
}

#strip > div + div {
    border-left: 1px solid var(--b);
    padding-left: 20px;
}

#strip .dots {
    margin-top: 5px;
    min-height: 28px;
}

.dots {
    gap: 8px;
}


/* =========================================
   4. MAIN WORKSPACE
========================================= */

main,
.cards {
    display: grid;
    grid-template-columns: 56fr 44fr;
    gap: 10px;
}

.cards {
    grid-template-columns: 1fr 1fr;
    gap: 7px;
    margin: 12px 0;
}


/* =========================================
   5. BUTTONS
========================================= */

button {
    color: inherit;
    background: #101E30;
    border: 1px solid #446077;
    border-radius: 8px;
    font: 600 14px system-ui;
    padding: 8px 14px;
    cursor: pointer;

    transition:
        background 0.18s,
        border-color 0.18s,
        transform 0.18s;
}

button:hover:enabled,
button:focus-visible,
.yes {
    border-color: var(--a);
    background: #193B42;
}

button:hover:enabled {
    transform: translateY(-1px);
}

button:disabled {
    cursor: default;
}

button.no {
    border-color: var(--R);
    background: #382631;
}

button.yes {
    border-color: var(--a);
    background: #193B42;
}

#start,
#again {
    background: #193B42;
    border-color: var(--a);
    color: var(--a);
    padding: 10px 24px;
    font-size: 15px;
    font-weight: 650;
    justify-content: center;
}


/* =========================================
   6. SELECTABLE STATE CARDS
========================================= */

.cards button {
    padding: 7px 12px;
    gap: 13px;
    font-size: 16px;
}

.node {
    border: 1px solid #ACC6DC;
    border-radius: 50%;
    width: 36px;
    height: 36px;
    flex-shrink: 0;
    justify-content: center;
    gap: 2px;
}

.node i {
    width: 7px;
    height: 7px;
    font-size: 0;
}

.double {
    outline: 1px solid #ACC6DC;
    outline-offset: 2px;
}

.cards small {
    margin-left: auto;
    font-size: 10px;
}


/* =========================================
   7. SIGNAL CIRCLES
========================================= */

i {
    display: grid;
    place-items: center;

    width: 22px;
    height: 22px;

    flex-shrink: 0;

    border-radius: 50%;

    background: var(--c);

    color: #091725;

    font: bold 12px system-ui;
}


/* Future signal positions */

.blank {
    border: 1px dashed #60798F;
    background: transparent;
}


/* Newly arriving signal */

.new {
    outline: 2px solid var(--gold);
    outline-offset: 2px;
    box-shadow: 0 0 7px #E6B66E55;
}


/* Discarded signals */

@keyframes fade {
    from {
        opacity: 1;
    }

    to {
        opacity: 0.22;
    }
}

.lost {
    animation: fade 0.55s forwards;
}


/* Retained useful memory */

.keep {
    box-shadow: 0 0 0 2px var(--a);
}


/* Mismatch indication */

.mismatch {
    border-bottom: 3px solid white;
}

.bad {
    color: var(--R);
}


/* =========================================
   8. STATE DIAGRAM
========================================= */

svg {
    display: block;
    width: 100%;
    height: 280px;
    margin: auto;
}

#map {
    display: flex;
    flex-direction: column;
}

progress {
    width: 100%;
    height: 6px;
    accent-color: var(--blue);
    margin: 7px 0;
}

footer,
#note {
    border-top: 1px solid var(--b);
    padding-top: 9px;
}

footer {
    font-size: 13px;
    color: var(--d);
}

footer strong {
    font-size: 15px;
}


/* =========================================
   9. VISUAL COMPARISON
========================================= */

.compare {
    display: grid;

    grid-template-columns:
        86px
        repeat(4, 32px)
        auto;

    align-items: center;
    row-gap: 8px;
    color: #BED0DE;

    margin-top: 10px;
}

#note {
    font-size: 13px;
}

#note p {
    margin: 4px 0;
}

#note strong {
    font-weight: 650;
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

.reason {
    color: #BED0DE;
    font-size: 13px;
}


/* =========================================
   10. OVERLAPPING DETECTION DISPLAY
========================================= */

.bands {
    display: grid;
    grid-template-columns: repeat(5, 42px);
    gap: 8px 0;
    margin: 20px 0;
    justify-items: center;
}

.band {
    border: 1px solid var(--a);
    border-radius: 6px;
    background: #193B42;
    color: var(--a);
    width: 100%;
    text-align: center;
    padding: 3px;
    font-size: 13px;
}

.success {
    color: var(--a);
}


/* =========================================
   11. RESPONSIVE DESIGN
========================================= */

@media (max-width: 980px) {

    #strip {
        flex-wrap: wrap;
        gap: 12px;
        padding: 10px;
    }

    #strip > div + div {
        border: 0;
        padding: 0;
    }

}


@media (max-width: 800px) {

    main {
        grid-template-columns: 1fr;
    }

    svg {
        height: auto;
        max-height: 280px;
    }

    h1 {
        font-size: 21px;
    }

    .dots {
        gap: 5px;
        flex-wrap: wrap;
    }

    .cards button {
        padding: 7px;
        gap: 7px;
    }

    .compare {
        grid-template-columns:
            72px
            repeat(4, 29px)
            auto;

        font-size: 12px;
    }

    small,
    label {
        letter-spacing: 0.3px;
    }

    .cards small {
        font-size: 9px;
        letter-spacing: 0;
    }

    header button {
        padding: 7px 10px;
    }

    footer {
        font-size: 12px;
        gap: 5px;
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


<!-- ======================================
     HEADER
======================================= -->

<header>

    <div>

        <small>
            Scientific Discovery · Guided Exercise III
        </small>

        <h1>
            Fluorescence Detector
        </h1>

    </div>

    <button id="reset">
        ↺ Reset
    </button>

</header>


<!-- ======================================
     CONTINUOUS SIGNAL STRIP
======================================= -->

<div id="strip"></div>


<!-- ======================================
     MAIN WORKSPACE
======================================= -->

<main>


    <!-- LEFT PANEL -->

    <section id="map">

        <div class="row">

            <h2>
                State diagram
            </h2>

            <strong id="count">
                0 / 8 unique transitions
            </strong>

        </div>

        <progress
            id="bar"
            max="8"
            value="0"
            aria-label="Transitions constructed"
        ></progress>

        <svg
            id="graph"
            viewBox="0 0 520 350"
            role="img"
            aria-label="Fluorescence detector state diagram"
        ></svg>

        <footer id="stats"></footer>

    </section>


    <!-- RIGHT PANEL -->

    <section
        id="panel"
        aria-live="polite"
    ></section>


</main>


<script>

/* =========================================
   12. DETECTOR CONFIGURATION
========================================= */

const $ = id => document.getElementById(id);


/*
    Useful memory associated with each state.

    S0 = Empty
    S1 = R
    S2 = RG
    S3 = RGR
*/

const mem = [

    "",
    "R",
    "RG",
    "RGR"

];


/*
    Continuous construction sequence

    G R R G R G G R G R R
*/

const train = "GRRGRGGRGRR";


/*
    Final verification sequence

    R G R G R
*/

const test = "RGRGR";


/*
    Reference Moore state machine.

    State      Red      Green     Output
    -----------------------------------
    S0         S1       S0          0
    S1         S1       S2          0
    S2         S3       S0          0
    S3         S1       S2          1

    This table checks participant answers.

    The discovered transition table is
    stored separately in the built Map.
*/

const ref = {

    "0G": 0,
    "0R": 1,

    "1R": 1,
    "1G": 2,

    "2R": 3,
    "2G": 0,

    "3G": 2,
    "3R": 1

};


/* =========================================
   13. STATE DIAGRAM PATHS
========================================= */

/*
        S0 ---------------- S1
         |                  |
         |                  |
         |                  |
        S3 ---------------- S2
*/

const paths = {

    // S0 receives Red

    "0R": "M177 83 H343",


    // S1 receives Green

    "1G": "M395 135 V229",


    // S2 receives Red

    "2R": "M343 266 H177",


    // S3 receives Green

    "3G": "M177 296 H343",


    // S2 receives Green

    "2G": "M353 250 L167 114",


    // S3 receives Red

    "3R": "M167 250 L353 114",


    // S0 Green self-loop

    "0G": "M88 46 C-5 -14 -5 180 81 111",


    // S1 Red self-loop

    "1R": "M432 46 C525 -14 525 180 439 111"

};


/* =========================================
   14. EDUCATIONAL EXPLANATIONS
========================================= */

const why = {

    "0G":
        "Green cannot start RGR. Wait for Red.",

    "0R":
        "Red matches the first signal. Keep R.",

    "1R":
        "The latest Red can begin a new pattern.",

    "1G":
        "Keep RG. One more Red completes RGR.",

    "2R":
        "RGR detected. S3 produces output 1.",

    "2G":
        "No useful ending remains. " +
        "Wait for a new Red.",

    "3G":
        "The previous pattern is complete. " +
        "The last two signals form RG and " +
        "can begin another RGR.",

    "3R":
        "The newest Red begins another possible pattern."

};


/* =========================================
   15. CONTEXT-SPECIFIC HINTS
========================================= */

const hint = {

    "0G":
        "Does G match the first letter of RGR?",

    "0R":
        "Look for a memory containing just the " +
        "first Red.",

    "1R":
        "RR differs from RG. Which Red can " +
        "still be followed by Green?",

    "1G":
        "Both letters match the start of RGR. " +
        "Keep the longest match.",

    "2R":
        "All three positions match. " +
        "Look for the completed pattern.",

    "2G":
        "RGG ≠ RGR · GG ≠ RG · G ≠ R",

    "3G":
        "The first RGR is complete. " +
        "Check the last two letters against RG.",

    "3R":
        "The first RGR is complete. " +
        "RR cannot start RGR. Check the last Red."

};


/* =========================================
   16. APPLICATION STATE
========================================= */

// Discovered transitions

let built;


// Current active state

let q;


// Number of processed signals

let n;


// Complete received signal history

let historyText;


// Detection positions

let hits;


// Current application mode

let mode;


// Automatic progression timer

let timer;


// Most recently executed transition

let last;


// Current pending transition

let key;


/* =========================================
   17. TIMER MANAGEMENT
========================================= */

function later(fn, milliseconds) {

    clearTimeout(timer);

    timer = setTimeout(
        fn,
        milliseconds
    );

}


/* =========================================
   18. SIGNAL CIRCLE GENERATOR
========================================= */

function dot(c, cls = "") {

    return `

        <i
            class="${cls}"
            style="--c:var(--${c})"
        >
            ${c}
        </i>

    `;

}


/* =========================================
   19. SIGNAL SEQUENCE GENERATOR
========================================= */

function line(sequence, newest = false) {

    return [...sequence].map(

        (c, i) => {

            const highlight =
                newest &&
                i === sequence.length - 1;

            return dot(
                c,
                highlight ? "new" : ""
            );

        }

    ).join("") || "Empty";

}


/* =========================================
   20. DRAW COMPLETE INTERFACE
========================================= */

function draw() {

    const total =

        mode === "verify" ||
        mode === "done"

        ? test.length
        : train.length;


    const c = historyText.slice(-1);


    // Continuous history with hidden future signals

    let historyDisplay = "";

    if (historyText.length > 0) {

        historyDisplay = line(
            historyText,
            true
        );

    }


    historyDisplay +=

        '<i class="blank"></i>'.repeat(

            total - historyText.length

        );


    // Signal information strip

    const signalItems = [

        [
            "Required",
            line("RGR")
        ],

        [
            total === 5
                ? "Verification history"
                : "Received history",

            historyDisplay
        ],

        [
            "Useful memory",
            line(mem[q])
        ],

        [
            "New signal",

            c
                ? dot(c, "new")
                : "—"
        ],

        [
            "Processed",
            n + " / " + total
        ]

    ];


    $("strip").innerHTML = signalItems.map(

        ([title, value]) => `

            <div>

                <label>
                    ${title}
                </label>

                <div class="dots">
                    ${value}
                </div>

            </div>

        `

    ).join("");


    // Unique transition progress

    $("count").textContent =

        built.size +
        " / 8 unique transitions";


    $("bar").value = built.size;


    // Current state, Moore output and detections

    $("stats").innerHTML = `

        State

        <strong>
            S${q}
        </strong>

        Output

        <strong>
            ${Number(q === 3)}
        </strong>

        Detections

        <strong>
            ${hits.length}
        </strong>

    `;


    /* -------------------------------------
       SVG ARROWHEADS
    ------------------------------------- */

    let g = "<defs>";


    for (const v of "RG") {

        g += `

            <marker

                id="${v}"

                markerWidth="13"

                markerHeight="13"

                refX="12"

                refY="6"

                orient="auto"

                markerUnits="userSpaceOnUse"

            >

                <path

                    d="M0 0L12 6L0 12Z"

                    fill="var(--${v})"

                />

            </marker>

        `;

    }


    g += "</defs>";


    /* -------------------------------------
       DRAW CONSTRUCTED TRANSITIONS
    ------------------------------------- */

    const orderedTransitions = [

        ...built.keys()

    ].sort(

        (a, b) =>

            (a === last) -
            (b === last)

    );


    for (const k of orderedTransitions) {

        const isRecent = k === last;

        const signal = k[1];

        const strokeWidth =
            isRecent ? 5 : 3;

        const opacity =
            isRecent ? 1 : 0.7;


        g += `

            <path

                d="${paths[k]}"

                fill="none"

                stroke="var(--${signal})"

                stroke-width="${strokeWidth}"

                stroke-linecap="round"

                opacity="${opacity}"

                marker-end="url(#${signal})"

            >

                <title>

                    S${k[0]} +

                    ${
                        signal === "R"
                            ? "Red"
                            : "Green"
                    }

                    → S${built.get(k)}

                </title>

            </path>

        `;

    }


    /* -------------------------------------
       DRAW DISCOVERED STATES
    ------------------------------------- */

    const visibleStates = new Set([

        0,

        ...built.values()

    ]);


    const positions = [

        [125, 83],

        [395, 83],

        [395, 281],

        [125, 281]

    ];


    for (const i of visibleStates) {

        const [x, y] = positions[i];

        const active = q === i;

        const stroke = active

            ? "#8AE1D2"

            : "#829EB6";


        const fill = active

            ? "#194348"

            : "#101E30";


        g += `

            <g

                transform="translate(${x} ${y})"

                stroke="${stroke}"

            >

                <circle

                    r="45"

                    stroke-width="${active ? 4 : 2}"

                    fill="${fill}"

                />

        `;


        // Double circle for S3

        if (i === 3) {

            g += `

                <circle

                    r="39"

                    fill="none"

                    stroke-width="2"

                />

            `;

        }


        // State identifier

        g += `

            <text

                text-anchor="middle"

                stroke="none"

                fill="#E0EDF5"

                font-size="23"

                font-weight="600"

                y="${i === 0 ? 8 : -2}"

            >

                S${i}

            </text>

        `;


        // Memory circles inside each state

        [...mem[i]].forEach(

            (value, j) => {

                const cx =

                    (
                        j -
                        (mem[i].length - 1) / 2

                    ) * 17;


                g += `

                    <circle

                        stroke="none"

                        cx="${cx}"

                        cy="16"

                        r="7"

                        fill="var(--${value})"

                    />

                `;

            }

        );


        g += "</g>";

    }


    $("graph").innerHTML = g;

    $("graph").setAttribute(

        "aria-label",

        "State diagram. Active state S" + q

    );

}


/* =========================================
   21. TRANSITION QUESTION PANEL
========================================= */

function question(choice = -1, auto = false) {

    draw();


    const correct = mode === "moving";


    // Previous useful memory plus incoming signal

    const sequence =

        mem[Number(key[0])] +
        key[1];


    const known = new Set([

        0,

        ...built.values()

    ]);


    /* -------------------------------------
       GENERATE ANSWER CARDS
    ------------------------------------- */

    let cards = "";


    if (!auto) {

        mem.forEach((signals, i) => {

            // Allow one new state to be created

            if (i > known.size) {
                return;
            }


            let className = "";


            if (choice === i) {

                className = correct

                    ? "yes"

                    : "no";

            }


            const miniSignals = signals

                ? line(signals)

                : "∅";


            const createLabel = known.has(i)

                ? ""

                : "<small>Create</small>";


            cards += `

                <button

                    data-q="${i}"

                    class="${className}"

                    ${correct ? "disabled" : ""}

                    aria-label="S${i}, ${signals || "empty"}"

                >

                    <span

                        class="node ${
                            i === 3
                                ? "double"
                                : ""
                        }"

                    >

                        ${miniSignals}

                    </span>

                    S${i}

                    ${createLabel}

                </button>

            `;

        });

    }


    /* -------------------------------------
       ALIGNED VISUAL COMPARISON
    ------------------------------------- */

    function comparisonRow(

        title,

        signals,

        received

    ) {

        let content = `

            <span>
                ${title}
            </span>

        `;


        [...signals].forEach((c, i) => {

            const fresh =

                received &&

                i === signals.length - 1;


            let effect = "";


            // Fade only discarded memory.
            // Never fade the complete history.

            if (received && correct) {

                const discarded =

                    i <

                    signals.length - mem[q].length;


                if (discarded) {

                    effect = "lost";

                } else if (!fresh) {

                    effect = "keep";

                }

            }


            // Highlight the RGG mismatch

            const mismatch =

                key === "2G" &&

                i === 2;


            const classes = [

                fresh ? "new" : "",

                effect,

                mismatch ? "mismatch" : ""

            ].join(" ");


            content += dot(c, classes);

        });


        content += "<b></b>".repeat(

            4 - signals.length

        );


        return content;

    }


    /* -------------------------------------
       DIFFICULT TRANSITION COMPARISONS
    ------------------------------------- */

    let comparisonInfo = "";


    if (key === "2G") {

        comparisonInfo = `

            <b class="bad">
                ✓ ✓ ×
            </b>

        `;

    } else if (key[0] === "3") {

        comparisonInfo = `

            <span style="color:var(--a)">
                RGR complete
            </span>

        `;

    }


    /* -------------------------------------
       CONTEXT-SPECIFIC FEEDBACK
    ------------------------------------- */

    let detail = "";


    if (correct) {

        // S2 + Green = RGG

        if (key === "2G") {

            detail += `

                <p class="reason">

                    RGG ≠ RGR · GG ≠ RG · G ≠ R

                </p>

            `;

        }


        detail += `

            <div class="feedback">

                <strong>

                    S${key[0]} → S${q} ·

                </strong>

                ${why[key]}

            </div>

        `;

    } else if (choice >= 0) {

        // Incorrect answer
        // Model and signal history remain unchanged

        detail = `

            <div class="feedback">

                <b class="bad">
                    Try again.
                </b>

                ${hint[key]}

            </div>

        `;

    }


    /* -------------------------------------
       RENDER RIGHT PANEL
    ------------------------------------- */

    const heading = auto

        ? "Using a learned transition"

        : "Which state should come next?";


    const signalName = key[1] === "R"

        ? "Red"

        : "Green";


    $("panel").innerHTML = `

        <h2>

            ${heading}

        </h2>

        <p>

            Keep the ending that can become
            the beginning of the required pattern.

        </p>


        <div class="compare">

            ${
                comparisonRow(
                    "Required",
                    "RGR",
                    false
                )
            }

            <span></span>

            ${
                comparisonRow(
                    "Combined",
                    sequence,
                    true
                )
            }

            ${comparisonInfo}

        </div>


        <div class="cards">

            ${cards}

        </div>


        <div id="note">

            S${key[0]} + ${signalName}

            · Previous memory

            ${mem[Number(key[0])] || "empty"}

            <div style="margin-top:5px">

                ${detail}

            </div>

        </div>

    `;

}


/* =========================================
   22. EXECUTE ACTUAL CONSTRUCTED MACHINE
========================================= */

function execute() {

    if (!built.has(key)) {

        throw new Error(

            "Transition has not been constructed: " +

            key

        );

    }


    // Remember executed transition

    last = key;


    // Read destination from discovered model

    q = built.get(key);


    // Increment processed signal count

    n++;


    // Moore output depends on current state

    if (q === 3) {

        hits.push(n);

    }

}


/* =========================================
   23. AUTOMATIC MOVEMENT
========================================= */

function move(auto) {

    // Lock answer controls

    mode = "moving";


    // Execute actual constructed transition

    execute();


    // Update diagram and explanation

    question(q, auto);


    const difficultTransitions = [

        "1R",

        "2G",

        "3G",

        "3R"

    ];


    // Timing for each transition type

    let delay;


    if (auto) {

        // Previously discovered transition

        delay = 1050;

    } else if (

        difficultTransitions.includes(key)

    ) {

        // Difficult reasoning

        delay = 3800;

    } else {

        // Straightforward transition

        delay = 1750;

    }


    // Automatic progression

    later(

        n === train.length

            ? verify

            : arrive,

        delay

    );

}


/* =========================================
   24. CONTINUOUS SIGNAL ARRIVAL
========================================= */

function arrive() {

    /*
        The current state is preserved.

        No independent scenario is created.

        The next signal is processed from
        the actual current state.
    */


    const incoming = train[n];


    // Determine pending transition

    key = q + incoming;


    // Append signal exactly once

    historyText += incoming;


    // Execute existing transitions automatically

    if (built.has(key)) {

        move(true);

        return;

    }


    // Ask only about undiscovered transitions

    mode = "ask";

    question();

}


/* =========================================
   25. CLEAR CURRENT RUN
========================================= */

function clearRun() {

    clearTimeout(timer);

    timer = null;

    q = 0;

    n = 0;

    hits = [];

    historyText = "";

    last = "";

    key = "";

}


/* =========================================
   26. RESET COMPLETE EXERCISE
========================================= */

function reset() {

    clearRun();


    // Remove all previously constructed edges

    built = new Map();


    mode = "ready";


    // Initially only S0 is visible

    draw();


    $("panel").innerHTML = `

        <h2>

            Build the detector

        </h2>

        <p>

            Follow 11 incoming fluorescence signals.
            Choose the next state whenever you
            encounter a new transition.

        </p>

        <p>

            Transitions you have already constructed
            will execute automatically.

        </p>

        <button id="start">

            Start

        </button>

    `;

}


/* =========================================
   27. AUTOMATIC FINAL VERIFICATION
========================================= */

function verify() {

    // Construction must be complete

    if (

        (
            n !== train.length &&
            mode !== "done"
        )

        ||

        built.size !== 8

    ) {

        return;

    }


    /*
        Start a fresh verification run.

        Preserve the constructed transition table.
    */

    clearRun();


    mode = "verify";


    draw();


    $("panel").innerHTML = `

        <h2>

            Construction complete · 11 / 11

        </h2>

        <p>

            All eight transitions have been constructed.

        </p>

        <p>

            Starting a fresh verification run from S0.

        </p>

    `;


    later(tick, 1600);

}


/* =========================================
   28. TRANSMIT VERIFICATION SIGNAL
========================================= */

function tick() {

    const incoming = test[n];


    // Determine actual transition

    key = q + incoming;


    // Append verification history

    historyText += incoming;


    // Use the participant's constructed table

    execute();


    const end = n === test.length;


    /*
        Successful verification requires:

        1. All five signals processed.
        2. Final state S3.
        3. Two detections.
        4. Detection positions 3 and 5.
    */

    const success =

        end &&

        q === 3 &&

        hits.length === 2 &&

        hits[0] === 3 &&

        hits[1] === 5;


    if (end) {

        mode = "done";

    }


    draw();


    /* -------------------------------------
       SHOW RECEIVED VERIFICATION SIGNALS
    ------------------------------------- */

    const marks = [...historyText].map(

        (c, i) => {

            const sharedRed =

                success &&

                i === 2;


            return dot(

                c,

                sharedRed ? "keep" : ""

            );

        }

    ).join("");


    /* -------------------------------------
       GENERATE ACTUAL DETECTION BANDS
    ------------------------------------- */

    const bands = hits.map(

        (position, i) => `

            <div

                class="band"

                style="

                    grid-row:${i + 2};

                    grid-column:
                        ${position - 2} / span 3;

                "

            >

                Signals ${position - 2}–${position}

            </div>

        `

    ).join("");


    /* -------------------------------------
       VERIFICATION HEADING
    ------------------------------------- */

    let heading;


    if (success) {

        heading = "Detector successfully designed!";

    } else if (end) {

        heading = "Verification failed";

    } else {

        heading = "Testing learned transitions";

    }


    /* -------------------------------------
       OVERLAPPING PATTERN EXPLANATION
    ------------------------------------- */

    let explanation;


    if (success) {

        explanation =

            "Red at position 3 ends the first RGR " +

            "and starts the second. " +

            "It belongs to both detections.";

    } else {

        explanation = why[key];

    }


    /* -------------------------------------
       DISPLAY VERIFICATION
    ------------------------------------- */

    $("panel").innerHTML = `

        <small>

            Verification · ${n} / ${test.length}

        </small>

        <h2 class="${success ? "success" : ""}">

            ${heading}

        </h2>


        <div class="bands">

            ${marks}

            ${bands}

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


    // Automatically transmit the next signal

    if (!end) {

        later(tick, 1350);

    }

}


/* =========================================
   29. RESET EVENT
========================================= */

$("reset").onclick = reset;


/* =========================================
   30. ANSWER EVENT HANDLER
========================================= */

/*
    One delegated event handler prevents
    duplicate event registration.
*/

$("panel").onclick = event => {

    const button = event.target.closest("button");


    if (

        !button ||

        button.disabled ||

        event.detail > 1

    ) {

        return;

    }


    // Start exercise

    if (

        mode === "ready" &&

        button.id === "start"

    ) {

        arrive();

        return;

    }


    // Repeat verification

    if (

        mode === "done" &&

        button.id === "again"

    ) {

        verify();

        return;

    }


    // Prevent clicks during automatic movement

    if (mode !== "ask") {

        return;

    }


    const destination = Number(

        button.dataset.q

    );


    // Incorrect response

    if (destination !== ref[key]) {

        /*
            Do not modify the discovered model.

            Do not change the active state.

            Do not advance the signal stream.
        */

        question(destination);

        return;

    }


    // Correct response

    built.set(

        key,

        destination

    );


    // Execute newly constructed transition

    move(false);

};


/* =========================================
   31. INITIALIZE APPLICATION
========================================= */

reset();


</script>

</body>

</html>
"""


# ==========================================
# DISPLAY THE STREAMLIT APPLICATION
# ==========================================

# Current Streamlit versions

if hasattr(st, "iframe"):

    st.iframe(
        page,
        height="content",
    )


# Compatibility with older Streamlit versions

else:

    from streamlit.components.v1 import html

    html(
        page,
        height=580,
        scrolling=True,
    )
