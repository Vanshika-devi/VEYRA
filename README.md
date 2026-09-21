::: {align="center"}
# ⚡ VEYRA

### Verified Energy Response Architecture

**Multimodal AI for Reliable Industrial Demand Flexibility**

```{=html}
<p>
```
`<img src="https://img.shields.io/badge/Challenge-Grid%20Reliability-0B6E4F?style=for-the-badge" alt="Challenge">`{=html}
`<img src="https://img.shields.io/badge/AI-Multimodal-5B8FF9?style=for-the-badge" alt="AI">`{=html}
`<img src="https://img.shields.io/badge/Deployment-Software--Only-7C4DFF?style=for-the-badge" alt="Software Only">`{=html}
```{=html}
</p>
```
```{=html}
<p>
```
`<img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">`{=html}
`<img src="https://img.shields.io/badge/PyTorch-ML%2FDeep%20Learning-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch">`{=html}
`<img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">`{=html}
`<img src="https://img.shields.io/badge/React-Frontend-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React">`{=html}
`<img src="https://img.shields.io/badge/TypeScript-Frontend-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">`{=html}
`<img src="https://img.shields.io/badge/OpenCV-Vision-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV">`{=html}
`<img src="https://img.shields.io/badge/OR--Tools-Optimization-4285F4?style=flat-square&logo=google&logoColor=white" alt="OR-Tools">`{=html}
`<img src="https://img.shields.io/badge/Whisper-Speech%20AI-412991?style=flat-square" alt="Whisper">`{=html}
```{=html}
</p>
```
**Yuva Yodha Energy Tech Hackathon 2026 • Challenge 03 --- Grid
Reliability & Renewable Intermittency**

**Solo Project • Vanshika Devi**
:::

------------------------------------------------------------------------

## 🚩 Problem

Industrial demand response can help the grid handle changing electricity
demand and renewable intermittency. The difficult part is that **a
factory's flexibility is not fixed**.

A factory may commit to providing a certain amount of flexible demand,
but its actual ability to respond can change when:

-   Production batches start or finish
-   Machines move between running, idle, or maintenance states
-   Urgent orders change production priorities
-   Previously interruptible loads become operationally important
-   Current energy consumption deviates from the expected pattern

This creates a reliability gap:

> **A commitment made earlier may not represent what the factory can
> safely deliver now.**

The grid therefore needs more than a static flexibility number. It needs
an estimate that is **continuously updated, confidence-aware,
explainable, and verifiable after the event**.

------------------------------------------------------------------------

## 💡 What is VEYRA?

**VEYRA (Verified Energy Response Architecture)** is a software-only AI
system that continuously estimates **how much industrial demand response
can realistically be relied upon**.

Instead of treating flexibility as a fixed number, VEYRA combines:

**Energy + Operations + Perception**

to build a current factory state and estimate its safe flexibility.

The system then monitors commitments, adapts when conditions change,
verifies what actually happened, and explains the reasoning using the
evidence available to the system.

### Core idea

``` text
             FACTORY EVIDENCE
                    │
       ┌────────────┼────────────┐
       │            │            │
    Energy      Operations    Perception
   telemetry     schedules     video/audio
       │            │            │
       └────────────┼────────────┘
                    ↓
          MULTIMODAL FACTORY STATE
                    ↓
           FLEXIBILITY FORECAST
                    ↓
          COMMITMENT GUARDIAN
                    ↓
        ADAPTIVE RESPONSE ALLOCATOR
                    ↓
              GRID RESPONSE
                    ↓
        COUNTERFACTUAL VERIFICATION
                    ↓
             EVIDENCE COPILOT
```

------------------------------------------------------------------------

## 🎯 Key Objectives

1.  **Understand the factory's current operational state**
2.  **Estimate safe demand flexibility instead of theoretical capacity**
3.  **Expose uncertainty and confidence**
4.  **Detect when a commitment becomes risky**
5.  **Find alternative response capacity when required**
6.  **Verify the response after a grid event**
7.  **Explain decisions using the evidence behind them**

------------------------------------------------------------------------

## 🧩 Core Features

### 1. Multimodal Factory State

**Question:** *What is happening in the factory right now?*

VEYRA combines:

-   Energy telemetry
-   Production schedules
-   Machine/line state
-   Short process videos
-   Operator updates

**Output:**

``` text
Current Factory State
├── Current load
├── Production state
├── Machine/line activity
├── Constraints
└── Confidence
```

------------------------------------------------------------------------

### 2. Flexibility Forecast

**Question:** *How much demand can safely be shifted?*

The forecasting layer estimates a safe response window rather than
assuming that every theoretically flexible load can actually be
interrupted.

Example prototype output:

``` text
Safe flexibility: 54 kW
Confidence:        91%
```

The confidence value is surfaced alongside the estimate so uncertainty
is visible to the operator.

------------------------------------------------------------------------

### 3. Commitment Guardian

**Question:** *Can the factory still deliver what it promised?*

The Guardian continuously compares:

``` text
Committed capacity
        vs.
Current safe capacity
```

Example:

``` text
Original commitment: 80 kW
Current safe capacity: 42 kW

Shortfall: 38 kW
Status: AT RISK
Reason: High-priority production batch
```

This allows the system to identify a deteriorating commitment before the
grid event exposes the gap.

------------------------------------------------------------------------

### 4. Adaptive Response Allocator

**Question:** *If one factory falls short, how can the response be
covered?*

VEYRA models alternative participating factories and considers:

-   Available flexibility
-   Confidence
-   Production impact
-   Response requirements
-   Operational constraints

The prototype uses **OR-Tools** for constrained allocation.

The objective is not simply to choose the factory with the largest
available load. The system looks for a feasible combination that covers
the modeled gap while respecting constraints.

------------------------------------------------------------------------

### 5. Counterfactual Verification

**Question:** *Did the promised response actually happen?*

After a response event, VEYRA estimates what consumption would likely
have been **without the intervention**.

``` text
Estimated counterfactual baseline
              ↓
          Observed load
              ↓
      Modeled response
```

Illustrative prototype scenario:

``` text
Baseline:        920 kW
Observed:        845 kW
Verified:         75 kW
```

These values are **illustrative prototype values**, not measured
industrial results.

The purpose is to reduce the risk of confusing normal production-related
load changes with actual demand response.

------------------------------------------------------------------------

### 6. Evidence Copilot

**Question:** *Why did VEYRA make this assessment?*

The GenAI layer converts structured system evidence into a
human-readable explanation.

Example:

> Factory A's flexibility decreased because a high-priority production
> batch started at 14:00. Visual analysis detected Line 2 operating,
> while energy consumption increased above its expected idle level.
> These signals reduced the safe flexibility estimate.

### Important design principle

**The LLM explains the system; it does not control the grid.**

Its responses are grounded in:

-   Energy telemetry
-   Production schedules
-   Visual events
-   Flexibility forecasts
-   Confidence scores

------------------------------------------------------------------------

## 🔄 End-to-End Workflow

VEYRA follows one continuous workflow:

``` text
PERCEIVE
   ↓
Understand current factory state

PREDICT
   ↓
Estimate safe flexibility + uncertainty

PROTECT
   ↓
Watch whether commitments remain credible

REPLACE
   ↓
Allocate alternative flexibility when needed

VERIFY
   ↓
Estimate actual response using a counterfactual baseline

EXPLAIN
   ↓
Provide an evidence-grounded explanation
```

------------------------------------------------------------------------

## 🏭 Example Scenario

Consider a grid event requiring **150 kW** of demand response.

### Before the event

VEYRA initially estimates:

``` text
Total available flexibility
≈ 175 kW
```

### New operational evidence

Factory A starts an urgent production batch.

Its safe flexibility falls:

``` text
80 kW committed
        ↓
42 kW currently safe
        ↓
38 kW shortfall
```

### Adaptive response

The Commitment Guardian flags Factory A as **at risk**.

The allocator searches other participating factories for a feasible
replacement while considering production impact and confidence.

### During/after the event

VEYRA estimates the counterfactual baseline and compares it with
observed demand.

Finally, the Evidence Copilot explains why the original commitment
changed and how the response was reassessed.

------------------------------------------------------------------------

## 🧠 Technical Architecture

``` text
┌───────────────────────────────────────────────┐
│                  INPUT LAYER                  │
│ Telemetry │ Schedules │ Video │ Audio        │
└───────────────────────┬───────────────────────┘
                        ↓
┌───────────────────────────────────────────────┐
│              PERCEPTION LAYER                 │
│ Vision │ Whisper │ Structured Multimodal     │
│ Fusion                                         │
└───────────────────────┬───────────────────────┘
                        ↓
┌───────────────────────────────────────────────┐
│             INTELLIGENCE LAYER                │
│ Factory State │ Forecast │ Confidence         │
└───────────────────────┬───────────────────────┘
                        ↓
┌───────────────────────────────────────────────┐
│               DECISION LAYER                  │
│ Commitment Guardian │ OR-Tools Allocation     │
└───────────────────────┬───────────────────────┘
                        ↓
┌───────────────────────────────────────────────┐
│             VERIFICATION LAYER                │
│ Counterfactual Baseline │ Response Estimate   │
└───────────────────────┬───────────────────────┘
                        ↓
┌───────────────────────────────────────────────┐
│              EXPLANATION LAYER                │
│ Evidence-grounded GenAI Copilot               │
└───────────────────────────────────────────────┘
```

------------------------------------------------------------------------

## 🛠️ Technology Stack

  Layer              Technologies
  ------------------ ---------------------------------------------------------------
  Frontend           React, TypeScript, Tailwind CSS, Charts
  Backend            FastAPI, WebSockets
  Database           PostgreSQL
  Machine Learning   PyTorch, scikit-learn, XGBoost / LightGBM
  Computer Vision    OpenCV, Vision Models
  Speech             Whisper
  Optimization       OR-Tools
  GenAI              Evidence-grounded LLM/VLM layer
  Data               Synthetic industrial telemetry, schedules, sample video/audio

------------------------------------------------------------------------

## 📊 Prototype Data

The MVP is intentionally **software-only**.

The demonstration can use:

-   Synthetic factory power telemetry
-   Production schedules
-   Machine-state data
-   Simulated grid-response events
-   Sample factory/process video
-   Sample operator audio
-   Scenario-generation logic

### Why simulation?

The objective of the hackathon prototype is to demonstrate the
**AI/decision workflow** without requiring custom industrial hardware or
access to proprietary factory systems.

Real deployment would require validated industrial datasets, plant
integration, security controls, and domain testing.

------------------------------------------------------------------------

## 🔐 Responsible AI Design

VEYRA is designed around a clear separation between **prediction,
optimization, and explanation**.

-   ML models estimate factory state and flexibility.
-   Optimization handles constrained response allocation.
-   Verification evaluates the event afterward.
-   GenAI explains structured evidence.
-   The LLM is **not** given free-form authority to control the grid.

This separation makes the prototype easier to inspect, test, and extend.

------------------------------------------------------------------------

## 🌱 Expected Impact

### For Grid Operators

-   More current visibility into industrial flexibility
-   Earlier detection of unreliable commitments
-   Ability to model alternative response capacity
-   Evidence-backed post-event verification

### For Factories

-   Better visibility into their own operational flexibility
-   Ability to account for production constraints
-   More transparent demand-response commitments
-   Explanations for why flexibility estimates change

### For Renewable-Heavy Grids

More dependable demand flexibility can help make demand-side response
easier to observe and coordinate as renewable generation becomes more
variable.

------------------------------------------------------------------------

## 🚀 Roadmap

### Phase 1 --- Prototype

-   Synthetic factory simulator
-   Multimodal factory-state estimation
-   Flexibility forecasting
-   Commitment Guardian
-   OR-Tools allocation
-   Counterfactual verification
-   Evidence Copilot

### Phase 2 --- Improved Models

-   More robust visual perception
-   Larger and more representative industrial datasets
-   Better uncertainty estimation
-   Improved scenario generation

### Phase 3 --- Deployment Research

-   Industrial system integration
-   Privacy-preserving deployment
-   Validation with real operational data
-   Grid/distribution-system integration

------------------------------------------------------------------------

## ⚠️ Current Limitations

VEYRA is currently a **prototype concept**, not a production
grid-control system.

Current limitations include:

-   Simulated industrial telemetry
-   Sample media rather than live plant feeds
-   No direct industrial control integration
-   Prototype-level forecasting models
-   Real deployment would require extensive validation and safety
    testing

------------------------------------------------------------------------

## 👩‍💻 Project

**VEYRA --- Verified Energy Response Architecture**

**Challenge:** Grid Reliability & Renewable Intermittency\
**Hackathon:** Yuva Yodha Energy Tech Hackathon 2026\
**Team:** Solo\
**Developer:** Vanshika Devi

------------------------------------------------------------------------

::: {align="center"}
### ⚡ Perceive → Predict → Protect → Replace → Verify → Explain

**Making industrial flexibility more observable, adaptive, and
verifiable.**
:::
