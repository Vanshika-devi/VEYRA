# VEYRA — Industrial Energy Dataset Inspection Notes

## 1. Purpose

This document records the initial inspection and understanding of the industrial energy monitoring dataset used for the VEYRA prototype.

The purpose of this inspection is to understand the structure, granularity, measurement fields, phase representation, and data-quality information before building forecasting, flexibility, verification, or optimization components.

The raw dataset is not modified during inspection.

---

# 2. Dataset

Dataset folder:

```text
Industrial Asset-Level Electrical Energy Dataset from a Manufacturing Facility (15-Minute Aggregates)
````

The dataset contains industrial electrical energy measurements at a 15-minute resolution.

The dataset is organized using Parquet files partitioned by:

* asset
* UTC date

Example:

```text
data_parquet/
└── asset_id=p_a/
    ├── dt_utc=2025-02-21/
    │   └── part-2025-02-21.parquet
    ├── dt_utc=2025-02-22/
    │   └── part-2025-02-22.parquet
    └── ...
```

Because the complete dataset is large, the initial inspection was performed on a small subset rather than loading the complete dataset into memory.

---

# 3. Asset Selected for Initial Inspection

The first asset inspected was:

```text
Asset ID: p_a
Asset Type: Press_Main
```

According to `AssetList.csv`, the asset has:

```text
asset_id: p_a
asset_type: Press_Main
em_manufacturer: Weidmüller
em_model: EM220
em_communication_protocol: modbus_tcp_ip
em_acquisition_pathway: gateway_modbus_tcp_to_plc
stream_start_utc: 21/02/2025 00:11
stream_end_utc: 31/12/2025 23:59
is_submeter: TRUE
```

The first data file inspected was:

```text
asset_id=p_a/
dt_utc=2025-02-21/
part-2025-02-21.parquet
```

---

# 4. Initial Dataset Shape

For the selected day:

```text
Rows: 384
Columns: 17
```

The data contains:

```text
96 unique timestamps
```

with a 15-minute interval between timestamps.

A complete day therefore contains:

```text
24 hours × 4 intervals/hour = 96 intervals
```

The 384 rows arise because each timestamp contains four phase-level records:

```text
L1
L2
L3
ALL
```

Therefore:

```text
96 timestamps × 4 phase records = 384 rows
```

---

# 5. Columns Observed

The inspected Parquet file contains the following 17 columns:

```text
AssetId
Phase
window_start_utc
DateKeyUtc
TimeKeyUtc
WindowStartLocal
HourLocal
DateLocal
Energy_kWh_15m
Demand_kW
AvgPower_kW_15m
Minutes
SecondsObserved
DataCoveragePct
IsReliableWindow
SecondsReliable
ReliableCoveragePct
```

---

# 6. Important Energy Fields

The main energy-related fields identified are:

```text
Energy_kWh_15m
Demand_kW
AvgPower_kW_15m
```

For the initial VEYRA implementation, `Demand_kW` is the primary field being considered for the asset-level demand signal.

The dataset also contains energy and average-power measurements that can be investigated later.

---

# 7. Data Quality Fields

The dataset contains several fields that provide information about measurement quality:

```text
DataCoveragePct
IsReliableWindow
SecondsObserved
SecondsReliable
ReliableCoveragePct
```

These fields are important for VEYRA because energy measurements should not automatically be treated as equally trustworthy.

The initial inspection showed that data coverage and reliability are separate concepts.

For example, some records can have:

```text
DataCoveragePct = 100%
```

while still having:

```text
IsReliableWindow = 0
```

Therefore, VEYRA should not use `DataCoveragePct` alone as a reliability indicator.

---

# 8. Initial Demand Statistics

For the complete `p_a` dataset file for 2025-02-21, across all phase records:

```text
Minimum Demand: 0.00 kW
Maximum Demand: 6.25 kW
Mean Demand: 1.25 kW
```

These statistics include the L1, L2, L3, and ALL records.

They should therefore not yet be interpreted as the final asset-level demand statistics.

The asset-level signal will use the `ALL` phase.

---

# 9. Phase Structure

The dataset contains four phase values:

```text
L1
L2
L3
ALL
```

The `ALL` record represents the aggregate of the three phase records for the inspected asset/day.

This was explicitly checked rather than assumed.

---

# 10. Phase Aggregation Check

For every timestamp in the inspected day, the following comparison was performed:

```text
L1 Demand_kW
+
L2 Demand_kW
+
L3 Demand_kW
```

versus:

```text
ALL Demand_kW
```

The first several timestamps showed matching values.

Example:

```text
Timestamp: 2025-02-21 00:00:00

L1 = 0.000000 kW
L2 = 0.001121 kW
L3 = 0.000000 kW

Phase sum = 0.001121 kW
ALL       = 0.001121 kW
```

Additional timestamps also matched.

The maximum absolute difference across all timestamps was:

```text
0.000000 kW
```

Very small floating-point differences such as:

```text
8.881784e-16
```

were observed internally and are effectively numerical floating-point noise.

## Conclusion

For the inspected `p_a` day:

```text
ALL = L1 + L2 + L3
```

within numerical precision.

Therefore, the initial VEYRA data pipeline will use the existing:

```text
Phase = ALL
```

records as the asset-level demand signal rather than summing the three phases again.

This avoids unnecessary aggregation and prevents accidental double counting.

---

# 11. Asset-Level `ALL` Signal

Filtering the inspected file to:

```text
Phase == "ALL"
```

produces:

```text
96 rows
```

which corresponds exactly to the 96 15-minute windows in the day.

Therefore, the intended asset-level representation is:

```text
Raw Parquet
    ↓
Phase == "ALL"
    ↓
96 asset-level 15-minute observations
```

---

# 12. Reliability of the `ALL` Signal

The reliability analysis was performed specifically on the `ALL` records.

Results for `p_a` on 2025-02-21:

```text
ALL rows: 96

Reliable ALL windows:
94 / 96

Average ALL reliable coverage:
98.61%

Minimum ALL reliable coverage:
12.44%

Maximum ALL reliable coverage:
100.00%
```

Therefore:

```text
94 of 96 ALL windows
```

were marked reliable.

However, the minimum reliable coverage was only:

```text
12.44%
```

This means that although the `ALL` signal was highly reliable on average for this inspected day, individual windows can have significantly lower measurement reliability.

---

# 13. Missing Values

The initial inspection found:

```text
AvgPower_kW_15m: 50 missing values
```

The following fields had no missing values in the inspected file:

```text
AssetId
Phase
window_start_utc
DateKeyUtc
TimeKeyUtc
WindowStartLocal
HourLocal
DateLocal
Energy_kWh_15m
Demand_kW
Minutes
SecondsObserved
DataCoveragePct
IsReliableWindow
SecondsReliable
ReliableCoveragePct
```

## Important handling decision

Missing `AvgPower_kW_15m` values will not automatically be replaced with zero.

A missing measurement does not by itself mean that the asset consumed zero power.

The missing values will be investigated later if `AvgPower_kW_15m` is required for a specific VEYRA component.

---

# 14. Important Data Engineering Decisions

Based on the initial inspection, the following decisions have been made.

## Decision 1 — Do not load the complete dataset

The dataset is large.

The initial development workflow will therefore work with:

```text
one asset
+
one or a small number of dates
```

before expanding to the complete dataset.

---

## Decision 2 — Do not modify raw data

The raw dataset will remain unchanged.

Any transformation will happen in the VEYRA application/data-processing layer.

Conceptually:

```text
RAW DATA
   ↓
Data Loader
   ↓
Processed / Feature Data
   ↓
VEYRA Models
```

---

## Decision 3 — Use `ALL` for asset-level demand

For the inspected asset/day:

```text
ALL = L1 + L2 + L3
```

within numerical precision.

Therefore:

```text
Phase == "ALL"
```

will be used for the initial asset-level demand representation.

We will not add L1, L2, L3, and ALL together.

---

## Decision 4 — Preserve reliability information

The processed data should retain:

```text
IsReliableWindow
ReliableCoveragePct
DataCoveragePct
SecondsReliable
```

rather than deleting unreliable observations immediately.

This allows later VEYRA components to make their own quality-aware decisions.

---

## Decision 5 — Do not assume operational state from energy data

The energy dataset provides electrical measurements and associated metadata.

The inspected data does not directly provide variables such as:

```text
machine_state
production_batch
urgent_order
production_priority
minimum_runtime
shift_constraint
recovery_penalty
```

These operational concepts are therefore not treated as measured fields from this dataset.

If VEYRA needs them for the prototype, they will be introduced later as a separate synthetic/simulation layer.

---

# 15. Current VEYRA Data Flow

The current understanding is:

```text
Industrial Energy Dataset
        │
        ▼
Asset/date Parquet partition
        │
        ▼
Filter Phase = ALL
        │
        ▼
Asset-level 15-minute demand
        │
        ├── Demand_kW
        ├── Energy_kWh_15m
        ├── AvgPower_kW_15m
        ├── IsReliableWindow
        └── ReliableCoveragePct
        │
        ▼
VEYRA data layer
        │
        ├── Flexibility Forecast
        ├── Commitment Guardian
        └── Counterfactual Verification
```

This is the current data foundation only.

The forecasting and flexibility logic has not yet been implemented.

---

# 16. What Has Been Verified

The following items have been directly inspected:

* [x] Dataset can be read from Parquet
* [x] `p_a` asset partition exists
* [x] Daily partition exists
* [x] 15-minute timestamps are present
* [x] 96 unique timestamps exist for the inspected day
* [x] Four phase records exist: L1, L2, L3, ALL
* [x] `ALL` matches the sum of L1/L2/L3 for the inspected day
* [x] `ALL` contains 96 rows for the day
* [x] Reliability fields are available
* [x] `ALL` reliability was measured
* [x] Missing values were identified
* [x] Raw data has not been modified

---

# 17. What Has Not Been Verified Yet

The following have not yet been established for the complete dataset:

* behavior of all assets
* reliability across all assets
* reliability across all dates
* whether the `ALL` relationship holds for every asset
* distribution of demand across assets
* demand patterns across multiple days
* weekday/weekend behavior
* production-related patterns
* actual flexible load capacity
* operational constraints
* response/recovery behavior
* counterfactual baseline performance

These should be investigated before making assumptions in the VEYRA models.

---

# 18. Next Development Step

The next implementation step is to create a reusable:

```text
EnergyDataLoader
```

The loader will:

1. receive an asset ID
2. receive a date
3. locate the corresponding Parquet partition
4. read only the required file
5. select `Phase == "ALL"`
6. return the asset-level data

The raw dataset will remain untouched.

Example intended usage:

```python
loader = EnergyDataLoader(DATASET_ROOT)

df = loader.load_day(
    asset_id="p_a",
    date="2025-02-21",
)
```

Expected result:

```text
96 rows
```

representing the 96 15-minute asset-level windows for that day.

---

# 19. Current Status

```text
Dataset understanding       COMPLETE FOR INITIAL SAMPLE
Parquet inspection          COMPLETE
Phase relationship          VERIFIED FOR INITIAL SAMPLE
ALL signal identification   VERIFIED FOR INITIAL SAMPLE
Reliability inspection      COMPLETE FOR INITIAL SAMPLE
Raw data protection         ESTABLISHED
Reusable data loader        NEXT
Feature engineering         NOT STARTED
Forecasting model           NOT STARTED
Flexibility model           NOT STARTED
Commitment Guardian         NOT STARTED
Allocator                   NOT STARTED
Counterfactual verification NOT STARTED
GenAI Evidence Copilot     NOT STARTED
```

---

# 20. Principle for Further Development

VEYRA will follow this development pattern:

```text
Inspect
   ↓
Verify
   ↓
Document
   ↓
Implement
   ↓
Test
   ↓
Expand
```

The system should not make assumptions about the industrial data when those assumptions can be checked directly.

````

### One small recommendation

Keep this document **exactly as a record of what we've verified**, rather than turning it into a polished marketing document.

Our project documentation should eventually have three different layers:

```text
README.md
    → What VEYRA is and how to run the project

data/README_DATA_INSPECTION.md
    → What we learned about the real dataset

backend/app/data/
    → Actual reusable data-loading code
