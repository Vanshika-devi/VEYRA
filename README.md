<div align="center">

# ⚡ VEYRA

### Verified Energy Response Architecture

**Multimodal AI for Reliable Industrial Demand Flexibility**

<p>
  <img src="https://img.shields.io/badge/Hackathon-Yuva%20Yodha%202026-0B6E4F?style=for-the-badge" alt="Hackathon">
  <img src="https://img.shields.io/badge/Challenge-03%20Grid%20Reliability-5B8FF9?style=for-the-badge" alt="Challenge">
  <img src="https://img.shields.io/badge/AI-Multimodal-7C4DFF?style=for-the-badge" alt="AI">
  <img src="https://img.shields.io/badge/Deployment-Software--Only-444444?style=for-the-badge" alt="Software Only">
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React">
  <img src="https://img.shields.io/badge/TypeScript-Frontend-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/PyTorch-Machine%20Learning-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch">
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV">
  <img src="https://img.shields.io/badge/OR--Tools-Optimization-4285F4?style=flat-square&logo=google&logoColor=white" alt="OR-Tools">
  <img src="https://img.shields.io/badge/Whisper-Speech%20AI-412991?style=flat-square" alt="Whisper">
</p>

**Yuva Yodha Energy Tech Hackathon 2026**

**Challenge 03 — Grid Reliability & Renewable Intermittency**

**Solo Project • Vanshika Devi**

</div>

---

# 📌 Table of Contents

* [Overview](#-overview)
* [Problem Statement](#-problem-statement)
* [Why Flexibility Is Difficult](#-why-flexibility-is-difficult)
* [What Is VEYRA](#-what-is-veyra)
* [Core Idea](#-core-idea)
* [System Workflow](#-system-workflow)
* [Six Core Components](#-six-core-components)
* [Technical Architecture](#-technical-architecture)
* [Data Architecture](#-data-architecture)
* [Dataset](#-dataset)
* [Dataset Exploration](#-dataset-exploration)
* [Data Quality](#-data-quality)
* [Project Structure](#-project-structure)
* [Technology Stack](#-technology-stack)
* [Master Dataset and ML Pipeline](#-master-dataset-and-ml-pipeline)
* [Modeling Strategy](#-modeling-strategy)
* [Demo Scenario](#-demo-scenario)
* [Counterfactual Verification](#-counterfactual-verification)
* [Evidence Copilot](#-evidence-copilot)
* [Responsible AI Design](#-responsible-ai-design)
* [Current Progress](#-current-progress)
* [Roadmap](#-roadmap)
* [Limitations](#-limitations)
* [How to Run](#-how-to-run)
* [Dataset Citation](#-dataset-citation)
* [Project Information](#-project-information)

---

# 🔎 Overview

**VEYRA — Verified Energy Response Architecture** is a software-only prototype for making industrial demand flexibility more **observable, adaptive, confidence-aware, and verifiable**.

The central idea is simple:

> A factory's ability to provide demand response is not a fixed number.

A factory can commit to a certain amount of flexible demand at one point in time, but its actual ability to respond can change before the grid event occurs.

VEYRA therefore connects:

```text
Energy
   +
Operations
   +
Perception
   ↓
Current Factory State
   ↓
Safe Flexibility Estimate
   ↓
Commitment Risk
   ↓
Adaptive Replacement
   ↓
Post-Event Verification
   ↓
Evidence-Based Explanation
```

The architecture follows six stages:

```text
PERCEIVE
    ↓
PREDICT
    ↓
PROTECT
    ↓
REPLACE
    ↓
VERIFY
    ↓
EXPLAIN
```

The goal is not to create a generic industrial energy dashboard.

The goal is to demonstrate a complete workflow around one question:

> **Can the grid trust what a factory currently says it can deliver?**

---

# 🚩 Problem Statement

Industrial demand response can help electricity grids manage changing demand and renewable intermittency.

However, industrial flexibility is strongly connected to the operational state of the factory.

Between the time a flexibility commitment is made and the time the grid actually requests a response, the factory may experience:

* Production batches starting or finishing
* Machine state changes
* Maintenance activities
* Urgent production orders
* Changes in production priorities
* Changes in interruptibility
* Unexpected load changes
* Measurement-quality problems

This creates a reliability problem.

A commitment made earlier may no longer represent what the factory can safely provide later.

For example:

```text
10:00
Factory commits
100 kW

        ↓

Production changes

        ↓

14:00
Safe flexibility
54 kW
```

The original commitment has not necessarily become physically impossible, but the operational context has changed.

VEYRA is designed to detect this change **before the grid event**, rather than discovering the problem only after the response has been requested.

---

# ⚠️ Why Flexibility Is Difficult

Traditional approaches can treat flexibility as a relatively static quantity:

```text
Factory flexibility = X kW
```

VEYRA treats it as a continuously changing estimate:

```text
Flexibility(t)
=
f(
    energy behavior,
    production state,
    machine state,
    operational constraints,
    historical behavior,
    measurement quality,
    confidence
)
```

This means the system should not only answer:

> "How much flexibility does this factory have?"

It should answer:

> "How much flexibility can this factory safely provide **right now**, and how confident are we in that estimate?"

---

# 💡 What Is VEYRA?

VEYRA stands for:

**Verified Energy Response Architecture**

It is a multimodal software architecture that combines energy telemetry with operational and perceptual evidence to estimate safe industrial demand flexibility.

The system has six major components:

1. **Multimodal Factory State**
2. **Flexibility Forecast**
3. **Commitment Guardian**
4. **Adaptive Response Allocator**
5. **Counterfactual Verification**
6. **Evidence Copilot**

These components are intentionally separated so that each stage can be tested, inspected, and explained independently.

---

# 🎯 Core Idea

VEYRA does not directly ask an LLM:

> "What should the grid do?"

Instead, the system separates responsibilities.

```text
Specialized models
        ↓
Predictions

Optimization
        ↓
Feasible allocation

Verification
        ↓
Measured/modelled response

GenAI
        ↓
Evidence-grounded explanation
```

This creates an important architectural boundary:

> **The GenAI layer explains structured evidence; it does not issue free-form grid-control commands.**

---

# 🔄 System Workflow

The complete workflow is:

```text
                    FACTORY EVIDENCE
                           │
          ┌────────────────┼────────────────┐
          │                │                │
       ENERGY          OPERATIONS       PERCEPTION
      telemetry         schedules        video/audio
          │                │                │
          └────────────────┼────────────────┘
                           ↓
                ┌─────────────────────┐
                │   FACTORY STATE     │
                │                     │
                │ State + confidence  │
                └──────────┬──────────┘
                           ↓
                ┌─────────────────────┐
                │ FLEXIBILITY FORECAST│
                │                     │
                │ Safe flexibility    │
                │ + uncertainty       │
                └──────────┬──────────┘
                           ↓
                ┌─────────────────────┐
                │ COMMITMENT GUARDIAN │
                │                     │
                │ Commitment vs safe  │
                └──────────┬──────────┘
                           ↓
                ┌─────────────────────┐
                │ RESPONSE ALLOCATOR  │
                │                     │
                │ OR-Tools optimizer  │
                └──────────┬──────────┘
                           ↓
                      GRID RESPONSE
                           ↓
                ┌─────────────────────┐
                │ COUNTERFACTUAL      │
                │ VERIFICATION        │
                └──────────┬──────────┘
                           ↓
                ┌─────────────────────┐
                │ EVIDENCE COPILOT    │
                │                     │
                │ Why did this happen?│
                └─────────────────────┘
```

---

# 🧩 Six Core Components

## 1. Multimodal Factory State

### Question

> What is happening in the factory right now?

VEYRA combines multiple evidence sources:

```text
Energy telemetry
       +
Production schedules
       +
Visual events
       +
Operator updates
       ↓
Current factory state
       +
Confidence
```

Possible state information includes:

* Current load
* Production state
* Machine/line activity
* Production priority
* Expected constraints
* Recent load deviation
* Visual machine state
* Operator-reported changes

The important output is not just a state label.

It also contains **confidence**.

Example:

```text
Factory State

Production:
Batch active

Line:
Line 2 running

Current load:
820 kW

Confidence:
91%
```

---

# 2. Flexibility Forecast

### Question

> How much demand can safely be shifted?

The flexibility layer estimates a safe response quantity rather than assuming that every theoretically interruptible load is available.

Example prototype output:

```text
Safe flexibility:
54 kW

Confidence:
91%
```

The estimate should eventually incorporate:

* Current load
* Historical load behavior
* Forecast demand
* Operating state
* Production constraints
* Recent changes
* Data quality
* Uncertainty

The system should expose uncertainty rather than hiding it.

---

# 3. Commitment Guardian

### Question

> Can the factory still deliver what it promised?

The Guardian compares:

```text
Committed capacity
        vs
Current safe capacity
```

Example:

```text
Committed:
80 kW

Safe now:
42 kW

Shortfall:
38 kW

Status:
AT RISK
```

The Guardian also provides a reason.

Example:

```text
Reason:
High-priority production batch detected.
```

This is important because a flexibility commitment can degrade before the grid event occurs.

---

# 4. Adaptive Response Allocator

### Question

> If one factory falls short, how can the response be covered?

Suppose:

```text
Grid requirement:
150 kW

Factory A shortfall:
38 kW
```

VEYRA searches alternative participating factories.

The allocator considers:

* Safe flexibility
* Confidence
* Production impact
* Response requirement
* Operational constraints

Example:

| Factory | Safe Flexibility | Confidence | Production Impact | Allocation |
| ------- | ---------------: | ---------: | ----------------- | ---------: |
| B       |            55 kW |        95% | Low               |      21 kW |
| C       |            28 kW |        87% | Medium            |       0 kW |
| D       |            34 kW |        92% | Low               |      17 kW |

Result:

```text
Replacement capacity:

21 kW + 17 kW
= 38 kW
```

The prototype uses **OR-Tools** for constrained optimization.

The optimization layer is deliberately separated from the GenAI layer.

---

# 5. Counterfactual Verification

### Question

> What response was actually delivered?

Simply observing that electricity consumption decreased is not enough.

The load could have decreased because:

* A production batch ended
* A machine naturally stopped
* A shift ended
* Production changed
* The grid event occurred

Therefore, VEYRA estimates a counterfactual:

> What would the load probably have been if the intervention had not happened?

Conceptually:

```text
Estimated baseline
        -
Observed load
        =
Estimated response
```

Example prototype scenario:

```text
Estimated baseline:
920 kW

Observed load:
845 kW

Verified response:
75 kW
```

These values are **illustrative prototype values**, not measured industrial results.

The purpose of this stage is to separate normal production-driven load movement from the modeled effect of the demand-response event.

---

# 6. Evidence Copilot

### Question

> Why did the system make this assessment?

The Evidence Copilot converts structured VEYRA evidence into a human-readable explanation.

Example:

```text
Why did Factory A's flexibility
fall from 80 kW to 42 kW?
```

The system can explain:

```text
The production schedule shows a high-priority batch
starting at 14:00. Visual analysis detected Line 2
operating, while energy consumption rose above its
expected idle level.

Together, these signals reduced the safe flexibility
estimate.
```

The Copilot can use evidence such as:

```text
✓ Energy telemetry
✓ Production schedule
✓ Visual event
✓ Flexibility forecast
✓ Confidence score
```

### Important boundary

```text
LLM
 ↓
Explain
Trace
Summarize
Answer "why?"
```

Not:

```text
LLM
 ↓
Direct grid control
```

The LLM remains outside the core control/optimization loop.

---

# 🏗️ Technical Architecture

```text
┌────────────────────────────────────────────────────┐
│                    INPUT LAYER                     │
│                                                    │
│ Energy telemetry │ Schedules │ Video │ Audio      │
└──────────────────────────┬─────────────────────────┘
                           ↓
┌────────────────────────────────────────────────────┐
│                 PERCEPTION LAYER                   │
│                                                    │
│ Vision │ Whisper │ Structured multimodal fusion    │
└──────────────────────────┬─────────────────────────┘
                           ↓
┌────────────────────────────────────────────────────┐
│                INTELLIGENCE LAYER                  │
│                                                    │
│ Factory state │ Forecast │ Confidence              │
└──────────────────────────┬─────────────────────────┘
                           ↓
┌────────────────────────────────────────────────────┐
│                  DECISION LAYER                    │
│                                                    │
│ Commitment Guardian │ OR-Tools Allocation          │
└──────────────────────────┬─────────────────────────┘
                           ↓
┌────────────────────────────────────────────────────┐
│                VERIFICATION LAYER                  │
│                                                    │
│ Counterfactual baseline │ Response estimation      │
└──────────────────────────┬─────────────────────────┘
                           ↓
┌────────────────────────────────────────────────────┐
│                EXPLANATION LAYER                   │
│                                                    │
│ Evidence-grounded GenAI Copilot                   │
└────────────────────────────────────────────────────┘
```

---

# 📊 Data Architecture

VEYRA uses a layered data approach.

```text
Original Dataset
      ↓
Raw Data
      ↓
Data Loading
      ↓
Quality / Metadata Integration
      ↓
Master Time-Series Dataset
      ↓
Feature Engineering
      ↓
Model Dataset
      ↓
ML Models
```

The project deliberately separates:

* Raw data
* Exploratory analysis
* Reusable data loading
* Master datasets
* Engineered features
* Model-ready datasets

This prevents exploratory analysis from becoming mixed into production application code.

---

# 🗂️ Dataset

VEYRA's current energy-analysis work uses the open dataset:

**An Open Industrial Energy Dataset with Asset-Level Measurements and High-Coverage 15-Minute Aggregates from a Manufacturing Facility**

The dataset was published in 2026 by Christopher Flynn, Trevor Murphy, Joseph Walsh, and Daniel Riordan.

### Dataset characteristics

According to the published dataset documentation:

* 43 monitored assets
* 15-minute resolution
* Approximately one year of observation
* 1,039,873 ALL-phase windows
* Approximately 2.96 GWh of measured energy
* Mean data coverage around 99.99%
* 97.72% of ALL-phase windows satisfy the reliability criterion
* Asset-level and distribution-level measurements
* Explicit data-quality indicators
* Documented instrumentation/configuration issues
* Gold-layer Parquet and CSV data

The dataset includes production and auxiliary systems such as:

* Presses
* Compressors
* Mixers
* Air handling units
* Heat pumps
* Utilities
* Distribution boards
* Grid import
* PV generation

Source: Flynn et al., 2026.

### Dataset

**Zenodo dataset:**

https://doi.org/10.5281/zenodo.19180972

### Dataset paper

https://doi.org/10.3390/data11050101

### License

The dataset is released under:

**Creative Commons Attribution 4.0 International (CC BY 4.0)**

Always retain the dataset citation and license information when redistributing or publishing work based on the dataset.

---

# 🔬 Dataset Exploration

Before modeling, the project performs structured exploratory analysis.

The analysis is separated into three notebooks.

## Notebook 01 — Dataset Overview

```text
notebooks/01_dataset_overview.ipynb
```

This notebook examines:

* Asset metadata
* Asset types
* Asset counts
* Submeter information
* Monitoring periods
* Manufacturers
* Meter models
* Communication protocols
* Acquisition pathways
* Asset topology
* Edge relationships
* Topology consistency
* Duplicate relationships

---

# Notebook 02 — Energy EDA

```text
notebooks/02_energy_eda.ipynb
```

This notebook studies representative assets across the different asset types.

The purpose is to understand:

* Typical demand
* Demand variability
* Daily energy
* Peak demand
* Hourly profiles
* Low-demand behavior
* Reliability
* Peak-to-average behavior
* Cross-asset correlations

Representative assets include examples from:

```text
Automation
Compressed Air
Electrical Distribution
Grid Import
PV Generation
HVAC
Presses
Process Mixing
Utilities
```

The notebook deliberately uses one representative asset per asset type for cross-type behavior analysis.

---

# Notebook 03 — Individual Asset Comparison

```text
notebooks/03_asset_comparison.ipynb
```

Notebook 03 extends the analysis from representative assets to the individual monitored assets.

It examines:

* Individual asset demand statistics
* Peak demand
* Average demand
* Demand variability
* Peak-to-average ratio
* Low-demand fractions
* Total energy
* Asset-type comparisons
* Reliability
* Daily energy
* High-demand assets
* High-variability assets
* Data-quality information

The purpose is to understand the diversity of the industrial energy system before building machine-learning features.

---

# Notebook 04 — Master Dataset

```text
notebooks/04_build_master_dataset.ipynb
```

This notebook is the transition from exploratory analysis to machine learning.

The goal is to create:

```text
master_energy_timeseries.parquet
```

followed by:

```text
master_features.parquet
```

and eventually:

```text
model_dataset.parquet
```

The master dataset will preserve the original measurement information while adding relevant asset metadata and time-aware quality information.

---

# 🧪 Data Quality

Data quality is treated as part of the modeling problem.

The dataset provides fields including:

```text
DataCoveragePct
ReliableCoveragePct
IsReliableWindow
Minutes
SecondsObserved
SecondsReliable
```

These fields are not discarded.

They allow the model pipeline to understand whether a measurement window is:

* Complete
* Partially observed
* Reliable
* Potentially affected by a known issue

---

# ⚠️ Known Measurement Issues

The dataset's quality metadata contains documented issues including:

```text
reversed_ct_polarity
phase_reference_misalignment
phase_reference_misalignment_multi_phase
phase_reference_misalignment_all_phases
ct_ratio_misconfiguration
tag_misconfiguration
```

These are treated as metadata rather than silently deleting affected observations.

The project intends to preserve:

```text
quality_issue_active
quality_issue_type
quality_issue_count
```

in the master time-series representation.

This is important because industrial data is rarely perfectly clean.

A model that works only after silently removing difficult measurements may not represent realistic industrial conditions.

---

# 🔌 Important Energy Data Interpretation

The dataset contains measurements at multiple electrical levels.

For example:

```text
Grid Import
    ↓
Distribution
    ↓
Individual Assets
```

Therefore, not every meter represents an individual machine.

For example:

```text
mi_a
```

represents grid import, while:

```text
sb_a
```

represents electrical distribution.

Individual production assets such as:

```text
p_a
p_c
p_f
```

represent equipment-level measurements.

These different hierarchy levels should not be treated as interchangeable.

The EdgeList describes declared relationships between monitored assets, but it does not by itself provide complete quantitative power-flow decomposition.

---

# ⚙️ Phase Handling

The energy data contains:

```text
L1
L2
L3
ALL
```

For asset-level analysis, the project uses:

```text
Phase == "ALL"
```

rather than manually summing the phases.

This avoids unnecessary duplication and follows the structure of the published dataset.

---

# 📈 Exploratory Findings

The initial analysis shows that industrial assets have substantially different operating characteristics.

Examples include:

### Relatively stable loads

Compressed-air and some auxiliary systems can show comparatively stable demand.

### Variable production loads

Presses and integrated automation cells can show larger changes in demand.

### Intermittent/bursty loads

Process mixing, extraction, and robotic assets can exhibit more intermittent behavior.

### System-level measurements

Grid import and distribution-level assets operate at a different scale from individual machines.

This supports VEYRA's central design decision:

> Flexibility should be modeled using asset-level behavior and operational context rather than assuming the entire factory behaves as one homogeneous load.

---

# 🧠 Master Dataset and ML Pipeline

The project does **not** use the EDA summary as the model-training dataset.

The EDA summary answers:

> What does the dataset look like?

The master dataset answers:

> What observations can we use to train a model?

The planned pipeline is:

```text
Raw Gold Dataset
        ↓
Master Energy Time Series
        ↓
Feature Engineering
        ↓
Model Dataset
        ↓
Train / Validation / Test
        ↓
Demand Forecasting
        ↓
Flexibility Estimation
```

---

# 🧮 Master Time-Series Dataset

The planned master dataset contains fields such as:

```text
AssetId
asset_type
window_start_utc
WindowStartLocal
HourLocal
DateLocal

Energy_kWh_15m
Demand_kW
AvgPower_kW_15m

Minutes
SecondsObserved
DataCoveragePct
SecondsReliable
ReliableCoveragePct
IsReliableWindow

quality_issue_active
quality_issue_type
quality_issue_count
```

This dataset becomes the foundation for subsequent feature engineering.

---

# 🛠️ Feature Engineering

The next stage will generate features such as:

### Time features

```text
hour
day_of_week
day_of_month
month
weekend_flag
```

### Historical demand features

```text
lag_1
lag_2
lag_4
lag_8
lag_16
lag_96
```

Because the data is at 15-minute resolution:

```text
lag_1  = 15 minutes
lag_4  = 1 hour
lag_8  = 2 hours
lag_16 = 4 hours
lag_96 = 24 hours
```

### Rolling features

Examples:

```text
rolling_mean_1h
rolling_mean_4h
rolling_mean_24h
rolling_std_1h
rolling_std_4h
rolling_max_24h
```

These features allow the model to understand recent and historical behavior.

---

# 🎯 Modeling Strategy

The dataset does not contain a direct ground-truth:

```text
flexibility_kW
```

label.

Therefore, the project does **not** pretend that a supervised flexibility target already exists.

The first modeling problem is:

> **Demand forecasting / expected-load estimation**

A future target can be defined from future demand.

For example:

```text
Current observations
        ↓
Historical features
        ↓
Forecast next demand window
```

Candidate models include:

* Baseline statistical models
* Linear regression
* Random Forest
* XGBoost
* LightGBM
* Temporal neural networks
* PyTorch-based forecasting models

The first implementation should use a simple interpretable baseline before moving to more complex models.

---

# 🔮 From Demand Forecasting to Flexibility

Once expected demand can be estimated reliably, VEYRA can begin estimating safe flexibility.

Conceptually:

```text
Expected demand
      +
Current state
      +
Historical operating envelope
      +
Operational constraints
      +
Measurement quality
      +
Uncertainty
      ↓
Safe flexibility estimate
```

This is different from simply defining:

```text
Flexibility = Current Load
```

or:

```text
Flexibility = Peak - Current Load
```

because those approaches ignore production constraints and operational risk.

---

# 🧠 Flexibility Is Not the Same as Low Demand

An important design principle in VEYRA is:

> Low electrical demand does not automatically mean that an asset is OFF or safely interruptible.

The energy dataset provides electrical measurements.

It does not, by itself, provide complete information about:

* Machine operating state
* Production priority
* Maintenance state
* Product quality constraints
* Process safety
* Recovery time
* Urgent orders

Therefore, VEYRA combines energy information with additional operational and perceptual evidence.

---

# 🎥 Multimodal Inputs

The future multimodal layer can use:

## Energy

```text
Current load
Historical load
Load deviation
Demand patterns
```

## Operations

```text
Production schedule
Production priority
Expected constraints
Operator updates
```

## Vision

```text
Machine running
Machine idle
Maintenance activity
Line activity
Visual indicators
```

## Speech

Operator updates can be converted into structured information using speech recognition.

The prototype architecture considers Whisper for this layer.

---

# 🎬 Demo Scenario

The prototype follows one complete grid-response event.

## Step 1 — Grid Need

```text
Grid response requirement:
150 kW
```

## Step 2 — Normal State

VEYRA initially estimates:

```text
Modeled flexibility:
175 kW
```

## Step 3 — New Evidence

Factory A starts an urgent production batch.

```text
New production state
        ↓
Energy deviation
        ↓
Visual activity
```

## Step 4 — Commitment Guardian

Factory A was committed for:

```text
80 kW
```

but its current safe capacity becomes:

```text
42 kW
```

Therefore:

```text
Shortfall:
38 kW
```

The Guardian marks the commitment:

```text
AT RISK
```

## Step 5 — Adaptive Allocation

The optimizer searches other factories.

Example:

```text
Factory B:
21 kW

Factory D:
17 kW

Total:
38 kW
```

The modeled gap is covered.

## Step 6 — Grid Event

The simulated response occurs.

## Step 7 — Verification

VEYRA estimates:

```text
Counterfactual baseline:
920 kW

Observed:
845 kW

Modeled response:
75 kW
```

## Step 8 — Explanation

The Evidence Copilot explains:

```text
Why did the flexibility estimate change?

Because a high-priority production batch started,
Line 2 became active, and energy consumption rose
above the expected operating pattern.
```

All numerical values in this demonstration are **illustrative prototype values** unless explicitly identified as measurements from the dataset.

---

# 🧪 Counterfactual Verification

A key idea in VEYRA is that post-event verification should not rely only on raw before/after comparisons.

Consider:

```text
Before event:
900 kW

After event:
820 kW
```

This does not automatically mean:

```text
Response = 80 kW
```

The factory may have naturally reduced production.

Instead:

```text
Expected baseline
        ↓
What would likely have happened?
        ↓
Observed load
        ↓
Estimated intervention effect
```

This makes the verification layer conceptually different from simple energy subtraction.

---

# 🤖 Evidence Copilot Architecture

The Copilot should receive structured evidence rather than raw unrestricted access to every system.

Example input:

```json
{
  "factory": "A",
  "committed_kw": 80,
  "safe_capacity_kw": 42,
  "confidence": 0.91,
  "production_state": "high_priority_batch",
  "visual_state": "line_2_running",
  "energy_deviation": "above_expected_idle"
}
```

The LLM can then produce an explanation.

The architecture is:

```text
Sensors / Models
      ↓
Structured Evidence
      ↓
Evidence Store
      ↓
LLM
      ↓
Human-readable Explanation
```

Not:

```text
LLM
 ↓
Direct industrial control
```

---

# 🔐 Responsible AI Design

VEYRA separates system responsibilities.

### Machine Learning

Used for:

* Forecasting
* State estimation
* Pattern recognition
* Uncertainty estimation

### Optimization

Used for:

* Response allocation
* Constraint handling
* Replacement capacity selection

### Verification

Used for:

* Baseline estimation
* Post-event response estimation

### GenAI

Used for:

* Explanation
* Evidence summarization
* Traceability
* Natural-language answers

This separation reduces the risk of allowing a generative model to make unrestricted operational decisions.

---

# 🏗️ Project Structure

The current project follows a separation between exploratory work, application code, data, and processed outputs.

```text
VEYRA/
│
├── backend/
│   │
│   ├── .venv/
│   │
│   ├── app/
│   │   │
│   │   ├── data/
│   │   │   ├── __init__.py
│   │   │   └── energy_loader.py
│   │   │
│   │   ├── models/
│   │   │
│   │   ├── schemas/
│   │   │
│   │   ├── services/
│   │   │
│   │   ├── simulator/
│   │   │
│   │   ├── __init__.py
│   │   └── main.py
│   │
│   ├── .gitignore
│   └── requirements.txt
│
├── data/
│   │
│   ├── raw/
│   │   └── Industrial Asset-Level Electrical Energy Dataset/
│   │
│   └── processed/
│
├── notebooks/
│   │
│   ├── 01_dataset_overview.ipynb
│   ├── 02_energy_eda.ipynb
│   ├── 03_asset_comparison.ipynb
│   └── 04_build_master_dataset.ipynb
│
├── .gitignore
├── LICENSE
└── README.md
```

---

# 📁 Directory Responsibilities

## `data/raw/`

Contains the original dataset.

The original dataset should remain untouched.

```text
raw
=
source of truth
```

---

## `data/processed/`

Contains derived datasets and summaries.

Examples:

```text
representative_asset_eda_summary.csv
representative_asset_behavior.csv
individual_asset_eda_summary.csv
master_energy_timeseries.parquet
master_features.parquet
model_dataset.parquet
```

---

## `notebooks/`

Used for:

* Dataset inspection
* EDA
* Visualization
* Feature exploration
* Dataset construction
* Modeling experiments

Exploratory analysis should remain here rather than accumulating inside the backend.

---

## `backend/app/data/`

Contains reusable data-access logic.

For example:

```text
energy_loader.py
```

is responsible for loading the energy dataset in a reusable way.

---

## `backend/app/models/`

Will contain model definitions.

Potential future contents:

```text
demand_forecaster.py
factory_state_model.py
flexibility_model.py
```

---

## `backend/app/services/`

Will contain application/business logic.

Potential services:

```text
commitment_guardian.py
allocator.py
verification.py
copilot.py
```

---

## `backend/app/simulator/`

Will contain the scenario simulator used to demonstrate:

```text
Grid event
     ↓
Factory state change
     ↓
Flexibility change
     ↓
Commitment risk
     ↓
Reallocation
     ↓
Verification
```

---

# 🛠️ Technology Stack

| Layer                   | Technology                                  |
| ----------------------- | ------------------------------------------- |
| Language                | Python                                      |
| Backend                 | FastAPI                                     |
| Real-time communication | WebSockets                                  |
| Frontend                | React                                       |
| Frontend language       | TypeScript                                  |
| Styling                 | Tailwind CSS                                |
| Visualization           | Interactive charts / Plotly during analysis |
| Data processing         | pandas, NumPy                               |
| Data storage            | Parquet / PostgreSQL                        |
| Machine Learning        | scikit-learn, XGBoost / LightGBM            |
| Deep Learning           | PyTorch                                     |
| Computer Vision         | OpenCV + vision models                      |
| Speech                  | Whisper / faster-whisper                    |
| Optimization            | OR-Tools                                    |
| GenAI                   | Local or deployable evidence-grounded LLM   |
| Development             | Jupyter + Python environment                |

---

# 💻 Development Philosophy

VEYRA is being developed as a student-engineer prototype rather than as a generated black-box application.

The project follows several principles:

### 1. Understand before implementing

Dataset behavior is explored before model training.

### 2. Separate EDA from production code

Notebooks are used for exploration.

Backend modules contain reusable application logic.

### 3. Preserve source data

Raw data remains unchanged.

### 4. Do not invent labels

If the dataset does not contain a flexibility target, the project does not pretend that it does.

### 5. Keep uncertainty visible

Predictions should expose confidence and quality information.

### 6. Separate prediction from optimization

Forecasting and allocation are different problems.

### 7. Keep GenAI outside the control loop

The LLM explains structured evidence instead of directly controlling the system.

---

# 📦 Current Progress

The project currently includes the following completed analysis stages.

## Completed

### Dataset overview

```text
01_dataset_overview.ipynb
```

Completed:

* Asset metadata analysis
* Asset type analysis
* Meter metadata
* Temporal coverage
* Edge/topology inspection
* Relationship analysis

### Representative asset EDA

```text
02_energy_eda.ipynb
```

Completed:

* Representative asset selection
* Availability analysis
* Demand statistics
* Demand distributions
* Hourly profiles
* Daily energy
* Peak demand
* Reliability
* Correlation
* Peak-to-average analysis
* Behavioral categorization

### Individual asset analysis

```text
03_asset_comparison.ipynb
```

Completed/planned finalization:

* All-asset comparison
* Demand statistics
* Variability analysis
* Peak behavior
* Reliability
* Asset-type comparisons
* Quality-log integration
* Key findings

### Next major stage

```text
04_build_master_dataset.ipynb
```

This is the transition from EDA to model-ready data.

---

# 🧭 Roadmap

## Phase 1 — Data Foundation

* [x] Dataset structure inspection
* [x] Asset metadata analysis
* [x] Topology analysis
* [x] Representative asset EDA
* [x] Individual asset comparison
* [x] Data-quality inspection
* [ ] Master time-series dataset
* [ ] Feature dataset
* [ ] Model dataset

---

# Phase 2 — Forecasting

* [ ] Establish persistence baseline
* [ ] Establish statistical baseline
* [ ] Train first ML demand model
* [ ] Evaluate forecasting error
* [ ] Add uncertainty estimation
* [ ] Compare models
* [ ] Save trained model

---

# Phase 3 — Factory State

* [ ] Define factory-state schema
* [ ] Integrate energy state
* [ ] Integrate production schedule
* [ ] Add simulated operational events
* [ ] Add vision events
* [ ] Add confidence scoring

---

# Phase 4 — Flexibility

* [ ] Define safe-flexibility methodology
* [ ] Combine forecast with operating envelope
* [ ] Add operational constraints
* [ ] Estimate confidence
* [ ] Build flexibility service

---

# Phase 5 — Commitment Guardian

* [ ] Commitment schema
* [ ] Safe-vs-committed comparison
* [ ] Risk thresholds
* [ ] Shortfall detection
* [ ] Evidence generation

---

# Phase 6 — Adaptive Allocation

* [ ] Factory participation model
* [ ] Flexibility constraints
* [ ] Production-impact constraints
* [ ] OR-Tools optimization
* [ ] Replacement allocation
* [ ] Scenario testing

---

# Phase 7 — Verification

* [ ] Counterfactual baseline
* [ ] Event-window definition
* [ ] Response estimation
* [ ] Verification metrics
* [ ] Evidence record

---

# Phase 8 — Evidence Copilot

* [ ] Structured evidence schema
* [ ] Evidence retrieval
* [ ] Local/small LLM integration
* [ ] Explanation generation
* [ ] Evidence traceability
* [ ] Guardrails against free-form control

---

# Phase 9 — Demo Application

* [ ] FastAPI services
* [ ] WebSocket event stream
* [ ] React dashboard
* [ ] Factory cards
* [ ] Commitment status
* [ ] Allocation visualization
* [ ] Verification result
* [ ] Evidence Copilot interface

---

# 🚀 Long-Term Vision

The prototype can eventually evolve toward a system capable of working with:

```text
Real industrial telemetry
        +
Real production systems
        +
Computer vision
        +
Operator input
        +
Grid signals
        ↓
Continuous flexibility estimation
```

A future deployment would require extensive:

* Industrial validation
* Cybersecurity review
* Safety engineering
* Plant integration
* Data governance
* Model validation
* Human oversight
* Grid/operator integration

The current project does not claim production deployment readiness.

---

# ⚠️ Current Limitations

VEYRA is currently a prototype.

Important limitations include:

### 1. No direct flexibility ground truth

The public energy dataset does not provide historical labels describing exactly how many kW each machine could safely shift during every interval.

Therefore, flexibility must initially be modeled rather than treated as a directly supervised label.

### 2. Limited operational context

Energy data alone cannot reveal every production constraint.

The prototype therefore introduces operational and perceptual inputs separately.

### 3. Prototype scenario values

Values such as:

```text
175 kW
80 kW
42 kW
38 kW
920 kW
845 kW
75 kW
```

used in the demonstration are illustrative unless explicitly identified as dataset measurements.

### 4. No industrial control integration

VEYRA does not currently control machines, breakers, drives, PLCs, or grid infrastructure.

### 5. Model validation is still in progress

The project is moving from:

```text
EDA
 ↓
Master dataset
 ↓
Model development
```

rather than claiming final ML performance before the models have been trained and evaluated.

---

# 🔐 Data and Privacy

The public research dataset used in this project contains anonymised asset identifiers.

The dataset publication states that the publicly released dataset contains processed 15-minute aggregates, while raw and intermediate data layers are not publicly available because of proprietary restrictions.

This project does not claim access to the underlying private industrial raw telemetry.

---

# 📚 Dataset Citation

If this project is published, submitted, or presented publicly, the dataset should be credited.

### Dataset paper

Flynn, C.; Murphy, T.; Walsh, J.; Riordan, D.
**An Open Industrial Energy Dataset with Asset-Level Measurements and High-Coverage 15-Minute Aggregates from a Manufacturing Facility.**
*Data*, 2026, 11(5), 101.

DOI:

https://doi.org/10.3390/data11050101

### Dataset repository

https://doi.org/10.5281/zenodo.19180972

### License

Creative Commons Attribution 4.0 International (CC BY 4.0).

The published paper identifies the dataset repository and license.

---

# 📎 External Resources

* Dataset: https://doi.org/10.5281/zenodo.19180972
* Dataset paper: https://doi.org/10.3390/data11050101
* Project challenge: Yuva Yodha Energy Tech Hackathon 2026
* Challenge: Grid Reliability & Renewable Intermittency

---

# 👩‍💻 Project Information

**Project:** VEYRA — Verified Energy Response Architecture

**Hackathon:** Yuva Yodha Energy Tech Hackathon 2026

**Challenge:** Challenge 03 — Grid Reliability & Renewable Intermittency

**Project Type:** Software-only prototype

**Team:** Solo

**Developer:** Vanshika Devi

---

# 🧠 Design Summary

VEYRA is built around one idea:

```text
A flexibility commitment should not be treated
as a static number.
```

Instead:

```text
FACTORY EVIDENCE
       ↓
PERCEIVE
       ↓
CURRENT STATE + CONFIDENCE
       ↓
PREDICT
       ↓
SAFE FLEXIBILITY
       ↓
PROTECT
       ↓
COMMITMENT RISK
       ↓
REPLACE
       ↓
ALTERNATIVE RESPONSE
       ↓
VERIFY
       ↓
ACTUAL / MODELED RESPONSE
       ↓
EXPLAIN
       ↓
EVIDENCE-GROUNDED COPILOT
```

The result is a prototype architecture for making industrial demand flexibility:

**More observable.**

**More adaptive.**

**More confidence-aware.**

**More verifiable.**

---

<div align="center">

# ⚡ PERCEIVE → PREDICT → PROTECT → REPLACE → VERIFY → EXPLAIN

### VEYRA

**Verified Energy Response Architecture**

**Yuva Yodha Energy Tech Hackathon 2026**

**Solo Project • Vanshika Devi**

</div>
