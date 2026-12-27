# Research Methodology (Initial Protocol)

## Problem formulation

At observation time t, use a history window of length T for each road user i to estimate one or more future position sequences over horizon H:

`X_i[t-T+1:t] -> Y_i[t+1:t+H]`

A future interaction module should consider the joint motion of multiple agents, not only independent per-object forecasts.

## Stage A — Dataset audit

- Preserve the original archives and record SHA-256 checksums.
- Inventory extensions, image dimensions, annotation files and directory hierarchy.
- Determine whether temporal frame names encode ordering and whether folders define valid sequences.
- Read provider documentation and annotation schemas before writing a parser.
- Verify whether instance IDs are consistent across frames. If not, do not fabricate ground-truth tracks.

## Stage B — Perception and tracking

- Establish an object detector and map classes explicitly.
- Evaluate detection quality by class and scene conditions.
- Apply a multi-object tracker only to valid ordered frame sequences.
- Measure track fragmentation, ID switches, short tracks and missed detections.
- Keep detector/tracker predictions distinct from ground-truth annotations.

## Stage C — Trajectory representation

Start with image-plane bounding-box centers and preserve frame index, timestamp/FPS, class, track ID and confidence. Test smoothing and missing-observation handling. Metric velocity requires camera calibration and a suitable road-plane mapping; do not label pixel displacement as metres/second.

## Stage D — Prediction baselines

1. Constant velocity.
2. Constant acceleration.
3. Data-driven LSTM/GRU after identity-consistent tracks are available.
4. Interaction-aware model (e.g. social pooling or attention) only after baselines and data suitability are established.

Use the same observation history, prediction horizon and test sequences for fair comparisons.

## Stage E — Collision/conflict estimation

Estimate candidate conflicts from predicted paths and uncertainty. Potential features include closest predicted approach, time-to-conflict, relative velocity, heading difference and road-user type. TTC alone is not a complete collision probability. A risk score must be calibrated and evaluated against documented conflict/event labels.

## Evaluation

- Trajectory: ADE, FDE, miss rate, and uncertainty-aware metrics if probabilistic forecasts are used.
- Detection: mAP and class-wise precision/recall.
- Tracking: HOTA/IDF1 or suitable tracking metrics where ground truth IDs exist.
- Risk: precision, recall, F1, PR-AUC, false alarms per unit time, lead time and calibration.
- Report results by road-user class, traffic density, occlusion, lighting and scene.

## Data split and leakage controls

Split by source drive/sequence where possible, not random adjacent frames. Prevent near-duplicate frames from leaking across train/validation/test. The held-out IDD Temporal Test Part II is reserved for final reporting.

## Decision gate

Before model training, confirm that the downloaded dataset actually contains the temporal identity and future-position supervision needed for trajectory prediction. If it does not, identify a compatible tracking/trajectory dataset or build carefully validated pseudo-tracks with clearly stated limitations.