# VEYRA — Verified Energy Response Architecture

<p align="center">
  <b>Turning industrial flexibility into a more reliable grid response.</b>
</p>

<p align="center">
  Software prototype for real-time industrial demand-response management
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python\&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-ML%20Models-ee4c2c?logo=pytorch\&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-f7931e?logo=scikit-learn\&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi\&logoColor=white)
![React](https://img.shields.io/badge/React-Dashboard-61dafb?logo=react\&logoColor=black)
![OR--Tools](https://img.shields.io/badge/OR--Tools-Optimization-4285F4?logo=google\&logoColor=white)
![WebSockets](https://img.shields.io/badge/WebSockets-Realtime-black)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Explainability-FFD21E?logo=huggingface\&logoColor=black)

</p>

---

## Overview

Renewable generation from solar and wind can change rapidly, creating situations where grid operators need additional flexibility within a short time window.

Industrial facilities can provide this flexibility by temporarily reducing or shifting selected loads. However, the amount of flexibility a factory can deliver is **not constant**.

A factory that can safely provide 100 kW at 17:40 may only be able to provide 35 kW at 18:00 because of:

* Urgent production orders
* Machine-state changes
* Deadline proximity
* Non-flexible process states
* Recovery requirements
* Previous delivery reliability

This creates an operational reliability problem for demand response:

> **A capacity commitment is only useful if the committed response can actually be delivered when the grid needs it.**

**VEYRA (Verified Energy Response Architecture)** is a software architecture designed to address this reliability gap.

Instead of treating every available kilowatt as equally reliable, VEYRA continuously evaluates whether industrial flexibility is **deliverable, safe to commit, replaceable when conditions change, and verifiable after activation.**

---

## Problem

Traditional demand-response approaches can focus primarily on available capacity.

VEYRA focuses on a different question:

### "Can this factory still deliver the response it committed to?"

Consider a grid event requiring a **500 kW reduction for 20 minutes**.

At 17:40:

```text
Factory C
Committed response: 100 kW
```

At 17:48:

```text
Urgent production order arrives
        ↓
Machine/process state changes
        ↓
Available flexibility falls
```

At 18:00:

```text
Committed: 100 kW
Available: 35 kW

Response gap: 65 kW
```

If the shortfall is discovered only when the grid event begins, the operator may already be unable to recover the missing response.

VEYRA attempts to identify and repair that risk **before activation**.

---

# Solution

VEYRA creates a continuous reliability workflow around industrial flexibility:

```text
Industrial Data
      │
      ▼
Factory State Modeling
      │
      ▼
Flexibility Forecast
      │
      ▼
Risk Assessment
      │
      ▼
Commitment Guardian
      │
      ├── Commitment still feasible
      │
      └── Commitment at risk
                │
                ▼
       Production-Aware
          Orchestration
                │
                ▼
        Replacement Response
                │
                ▼
          Grid Event
                │
                ▼
     Counterfactual Verification
                │
                ▼
       Verified Event Outcome
                │
                ▼
       Reliability Update
```

The system therefore covers the lifecycle:

**Assess → Commit → Monitor → Repair → Respond → Verify → Learn**

---

# Core Features

## 1. Reliability Passport

Each participating factory receives a decision-oriented flexibility profile.

The passport represents more than a single capacity number.

Example:

```text
Factory B

Safe Flexibility       100 kW
Response Time          4 min
Safe Duration          30 min
Failure Risk           2.0%
Verified Delivery      97.4%
```

The passport combines:

* Meter/load history
* Production schedule
* Production quantity
* Machine/process state
* Orders and deadlines
* Recovery requirements
* Historical response performance

### Output

VEYRA estimates:

* Safe operating range
* Current flexibility
* Confidence
* Delivery reliability
* Conditions that may make the commitment unsafe

---

## 2. Flexibility Forecast & Risk

VEYRA estimates **deliverable flexibility**, rather than simply theoretical capacity.

The forecasting layer considers current factory conditions and historical delivery behavior.

Example:

```text
Factory A

Predicted flexibility:       128 kW
95% prediction range:     114–139 kW
Estimated failure risk:       3.2%
```

Potential risk signals include:

* Production surges
* Deadline proximity
* Machine state
* Process constraints
* Recovery penalties
* Historical reliability

This produces a more decision-oriented representation of flexibility.

---

## 3. Commitment Guardian

The **Commitment Guardian** continuously monitors accepted commitments.

Example:

```text
17:40
Commitment accepted
Factory C → 100 kW

        ↓

17:48
Factory state changes

        ↓

17:49
Available flexibility → 35 kW

        ↓

65 kW commitment gap detected

        ↓

Replacement search triggered
```

Instead of waiting for the grid event to expose the failure, VEYRA triggers a **pre-event re-optimization**.

This is one of the central components of VEYRA.

---

## 4. Production-Aware Orchestration

When a commitment becomes unsafe, VEYRA searches for replacement capacity.

The optimization considers both grid requirements and industrial constraints.

### Objective

**Maximize**

* Reliable grid response

**Minimize**

* Production penalty
* Deadline impact
* Recovery cost
* Commitment failure risk

Example:

```text
Grid request = 300 kW

Factory A → 150 kW | 18% risk | Not selected
Factory B → 100 kW |  2% risk | Selected
Factory C →  80 kW |  0% risk | Selected
Factory D → 120 kW |  5% risk | Selected

Selected response:

100 + 80 + 120 = 300 kW
```

The optimization layer uses **OR-Tools** to solve the response-selection problem under explicit constraints.

---

## 5. Counterfactual Verification

After a demand-response event, VEYRA estimates what energy consumption would have been **without the intervention**.

```text
                    ┌────────────────────┐
                    │ Counterfactual     │
                    │ baseline           │
                    │                    │
                    │ 1,000 kWh          │
                    └─────────┬──────────┘
                              │
                              │ compare
                              ▼
                    ┌────────────────────┐
                    │ Observed event     │
                    │ consumption        │
                    │                    │
                    │ 810 kWh            │
                    └────────────────────┘

Verified reduction = 1,000 − 810
                   = 190 kWh
```

This helps distinguish an actual demand-response action from a normal reduction caused by lower production.

The result can then be used to update future reliability estimates.

---

# Why VEYRA?

The core idea is not simply:

> "Predict factory energy consumption."

Instead, VEYRA addresses the complete reliability lifecycle of an industrial flexibility commitment.

| Capability                                 | Capacity-only approach | VEYRA |
| ------------------------------------------ | ---------------------: | ----: |
| Estimate available capacity                |                      ✓ |     ✓ |
| Consider production state                  |                Limited |     ✓ |
| Estimate commitment risk                   |                Limited |     ✓ |
| Monitor after commitment                   |                Limited |     ✓ |
| Detect pre-event degradation               |                      — |     ✓ |
| Automatically search for replacement       |                Limited |     ✓ |
| Consider production/recovery penalties     |                Limited |     ✓ |
| Verify response against counterfactual     |                Limited |     ✓ |
| Feed verified performance into reliability |                      — |     ✓ |

---

# Technical Architecture

VEYRA is designed as a software-first prototype and can operate using simulated industrial data.

```text
┌───────────────────────────────────────────────┐
│                DATA LAYER                     │
│                                               │
│  Synthetic factories                         │
│  Power consumption                            │
│  Production data                              │
│  Machine/process states                       │
└──────────────────────┬────────────────────────┘
                       │
                       ▼
┌───────────────────────────────────────────────┐
│             REAL-TIME STATE LAYER              │
│                                               │
│  FastAPI                                      │
│  WebSockets                                   │
│  Current commitments                          │
│  Grid events                                  │
└──────────────────────┬────────────────────────┘
                       │
             ┌─────────┴─────────┐
             ▼                   ▼
┌────────────────────┐  ┌───────────────────────┐
│   ML / RISK        │  │    OPTIMIZATION       │
│                    │  │                       │
│ scikit-learn       │  │ OR-Tools              │
│ PyTorch            │  │                       │
│                    │  │ Production constraints│
│ Forecasting        │  │ Response selection    │
│ Risk estimation    │  │ Replacement planning  │
└─────────┬──────────┘  └───────────┬───────────┘
          │                         │
          └────────────┬────────────┘
                       ▼
             ┌──────────────────┐
             │    VERIFICATION  │
             │                  │
             │ Baseline         │
             │ Actual load      │
             │ Event score      │
             └────────┬─────────┘
                      │
                      ▼
             ┌──────────────────┐
             │  REACT DASHBOARD │
             │                  │
             │ Factory state    │
             │ Risk             │
             │ Rebalancing      │
             │ Verification     │
             └──────────────────┘
```

An optional **Hugging Face inference API** can convert system decisions into plain-language explanations. It is used as an explanation layer rather than as the core control mechanism.

---

# Technology Stack

| Layer                   | Technology                      | Purpose                              |
| ----------------------- | ------------------------------- | ------------------------------------ |
| Programming             | **Python**                      | Core system and ML development       |
| Machine Learning        | **scikit-learn**                | Forecasting and risk models          |
| Deep Learning           | **PyTorch**                     | Advanced modeling experiments        |
| Optimization            | **OR-Tools**                    | Production-aware response selection  |
| Backend                 | **FastAPI**                     | API and application backend          |
| Real-time communication | **WebSockets**                  | Live state and event updates         |
| Frontend                | **React**                       | Operational dashboard                |
| AI explanation          | **Hugging Face Inference API**  | Plain-language decision explanations |
| Data                    | **Synthetic industrial data**   | Prototype simulation                 |
| Architecture            | **Local-first / software-only** | Reproducible prototype               |

---

# Example End-to-End Scenario

### Grid event

The grid requests:

```text
500 kW reduction
20-minute response window
```

### Initial commitment

```text
Factory C → 100 kW
Factory B → 150 kW
Factory D → 250 kW
```

### Operating condition changes

Factory C receives an urgent production order.

```text
Factory C

100 kW committed
        ↓
35 kW available
```

VEYRA detects:

```text
65 kW response gap
```

### Guardian action

The Commitment Guardian triggers replacement search before activation.

### Orchestrator

The optimizer evaluates:

* Available capacity
* Risk
* Production impact
* Deadline impact
* Recovery cost

and selects replacement capacity.

### Event

The grid receives the required response.

### Verification

VEYRA compares:

```text
Counterfactual baseline
        vs.
Actual event consumption
```

and calculates the verified response.

### Learning

The verified outcome updates the factory's future reliability profile.

---

# Implementation Roadmap

## Phase 1 — Data & Simulation

* Generate synthetic industrial factories
* Simulate power consumption
* Model production schedules
* Generate machine-state changes
* Simulate grid events

## Phase 2 — Reliability Models

* Train flexibility forecasting models
* Estimate commitment risk
* Calibrate confidence estimates
* Build factory reliability profiles

## Phase 3 — Guardian & Optimization

* Implement continuous commitment checks
* Detect degrading commitments
* Generate response gaps
* Optimize replacement capacity using OR-Tools

## Phase 4 — Verification & Benchmarking

* Implement counterfactual baselines
* Compare predicted and observed response
* Measure verified delivery
* Benchmark against capacity-only strategies

## Phase 5 — Pilot Integration

Future validation can use:

* Smart-meter data
* Production data
* Real machine/process constraints
* Industrial operating schedules

---

# Evaluation Metrics

The prototype can be evaluated using measurable operational metrics:

### Grid response

* Requested response vs. delivered response
* Remaining grid gap
* Response activation time

### Reliability

* Commitment failure rate
* Risk prediction accuracy
* Verified delivery percentage

### Industrial impact

* Production penalty
* Deadline violations
* Recovery cost

### Verification

* Baseline prediction error
* Verified energy reduction
* False attribution rate

### Optimization

* Grid response achieved
* Number of replacement actions
* Production cost of response

---

# Innovation

VEYRA's differentiation comes from combining multiple stages of industrial flexibility management into one reliability workflow.

### 1. Reliability Passport

Represents the **conditions under which capacity can be trusted**, rather than storing capacity as a static number.

### 2. Commitment Guardian

Risk is recalculated **after a commitment has been accepted**, allowing the system to identify degradation before the grid event.

### 3. Production-aware replacement

Replacement capacity is selected using operational constraints and costs instead of simply choosing the largest available load.

### 4. Counterfactual verification

The system evaluates whether the measured reduction was actually attributable to the grid intervention.

### 5. Reliability feedback loop

Verified event outcomes can influence future flexibility and reliability estimates.

---

# Expected Impact

VEYRA is intended to make industrial demand response more dependable as a grid resource.

Potential operational benefits include:

* Higher verified grid delivery
* Fewer last-minute response shortfalls
* Better visibility into industrial flexibility
* Lower production-risk exposure
* More traceable demand-response performance
* Greater confidence when using industrial loads for renewable balancing

### Primary success criterion

> **Deliver the requested grid response while keeping production constraints satisfied.**

---

# Current Prototype Scope

The prototype is designed to demonstrate the complete software workflow using simulated industrial data.

Current scope includes:

* Factory state simulation
* Flexibility estimation
* Risk assessment
* Commitment monitoring
* Replacement optimization
* Counterfactual verification
* Real-time dashboard
* Decision explanations

The prototype does **not** require physical industrial hardware.

---

# Project Structure

```text
VEYRA/
│
├── backend/
│   ├── api/
│   ├── models/
│   ├── services/
│   ├── optimization/
│   ├── verification/
│   └── main.py
│
├── frontend/
│   ├── src/
│   ├── components/
│   ├── pages/
│   └── ...
│
├── data/
│   ├── synthetic/
│   └── samples/
│
├── ml/
│   ├── forecasting/
│   ├── risk/
│   └── evaluation/
│
├── optimization/
│   └── response_optimizer.py
│
├── verification/
│   └── counterfactual.py
│
├── docs/
│
├── requirements.txt
├── README.md
└── LICENSE
```

> The exact repository structure may differ as implementation evolves.

---

# Getting Started

## Prerequisites

* Python 3.x
* Node.js
* npm

## Backend

```bash
cd backend

python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the API:

```bash
uvicorn main:app --reload
```

---

## Frontend

```bash
cd frontend
npm install
npm run dev
```

The React dashboard will then connect to the backend and display factory state, commitment risk, orchestration decisions, and verification results.

---

# Demonstration Flow

The recommended prototype demonstration is:

```text
1. Create grid event
        ↓
2. Commit factory flexibility
        ↓
3. Change factory operating state
        ↓
4. Commitment Guardian detects degradation
        ↓
5. Response gap is calculated
        ↓
6. OR-Tools selects replacement capacity
        ↓
7. Grid response is maintained
        ↓
8. Counterfactual verification calculates delivered response
```

The key demonstration is not simply the dashboard.

It is the **automated response-repair sequence**.

---

# Challenge Alignment

**Yuva Yodha Energy Tech Hackathon 2026**

### Selected Challenge

**Grid Reliability & Renewable Intermittency**

VEYRA addresses the challenge by providing a software control and verification layer for industrial demand-side flexibility.

The system focuses on making industrial flexibility more dependable during periods when renewable generation changes rapidly or grid conditions tighten.

---

# Team

### Vanshika Devi

**Team Lead • Solo**

Computer Science & Information Technology

Responsibilities:

* System architecture
* ML & risk modeling
* Optimization
* Backend development
* React dashboard
* Prototype integration

---

# Future Work

Potential extensions include:

* Real industrial smart-meter integration
* More advanced time-series forecasting
* Probabilistic flexibility estimation
* Real-time industrial data connectors
* Federated/privacy-preserving learning
* Integration with DER/grid management systems
* Historical event replay and benchmarking
* Automated model recalibration
* Production-grade monitoring and observability

---

# License

This project is developed as a prototype for the **Yuva Yodha Energy Tech Hackathon 2026**.

See `LICENSE` for usage terms.

---

<p align="center">
  <b>VEYRA</b><br>
  Verified Energy Response Architecture
  <br><br>
  <i>Industrial flexibility should be measured not only by what is available, but by what can be reliably delivered.</i>
</p>
