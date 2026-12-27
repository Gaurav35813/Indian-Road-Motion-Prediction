# Indian Road Motion Prediction

Research project for **interaction-aware vehicle and road-user trajectory prediction and collision-risk estimation in heterogeneous Indian traffic**.

**Status:** Research scaffold initialized. No model has been trained and no performance claims are made.

## Research objective

Given a sequence of road-scene frames, detect and track road users, estimate their observed motion, predict plausible future trajectories, and estimate potential conflicts between road users.

The intended setting includes mixed Indian traffic: cars, two-wheelers, three-wheelers, buses, trucks, bicycles and pedestrians.

## Planned pipeline

1. Dataset audit and sequence reconstruction
2. Object detection and class mapping
3. Multi-object tracking and track-quality checks
4. Trajectory extraction and coordinate handling
5. Constant-velocity and constant-acceleration baselines
6. LSTM/GRU and interaction-aware trajectory models
7. Conflict estimation and risk calibration
8. Evaluation, ablations and qualitative analysis

## Dataset policy

The project plans to use the official [India Driving Dataset (IDD)](https://indiadrivingdata.org/) / [INSAAN dataset portal](https://insaan.iiit.ac.in/datasets/).

IDD Temporal is described by the dataset maintainers as temporally nearby frames (approximately ±15 frames) associated with IDD segmentation/detection data. Do **not** assume these files form continuous videos or that object identity tracks are supplied. The first implementation step is to inspect the downloaded archive and verify its actual structure, annotations, frame ordering and sequence boundaries.

Recommended split policy:
- IDD Temporal Train: training and training-only experiments.
- IDD Temporal Val: model selection and tuning.
- IDD Temporal Test Part II: final held-out evaluation only.
- Previously collected Delhi road video: separate qualitative external test, not mixed into training without a documented protocol.

Never train or tune on the held-out test partition.

## Data placement

Keep dataset archives and extracted data outside Git version control. Suggested local layout:

```text
data/
  raw/
    idd_temporal_train_part_2/
    idd_temporal_val/
    idd_temporal_test_part_2/
  processed/
  manifests/
```

Only put small manifests, scripts and documentation in Git. Do not upload dataset images, videos, annotations, model weights, credentials or other restricted material.

## Quick start

Create the environment (Python 3.10 or 3.11 recommended):

```powershell
conda create -n indian-motion python=3.10 -y
conda activate indian-motion
python -m pip install -r requirements.txt
```

Inspect a dataset directory:

```powershell
python scripts/inspect_dataset.py --root "D:\path\to\idd_temporal_train_part_2" --output data/manifests/train_part_2_inventory.json
```

The inventory script reports file types and likely sequence directories. It does not modify the dataset.

## Evaluation principles

Trajectory metrics (ADE/FDE) are meaningful only when ground-truth future positions and valid identity/sequence associations exist. Collision-risk evaluation additionally requires a defensible conflict label or event definition. Report data limitations, coordinate assumptions, frame rate, prediction horizon, missing tracks and false alarms. Image-space overlap is not equivalent to physical collision probability.

## Repository map

- `PROJECT_STATUS.md`: authoritative project state and next actions.
- `docs/methodology.md`: research protocol and assumptions.
- `scripts/inspect_dataset.py`: read-only dataset inventory.
- `src/`: implementation modules (to be added in verified stages).
- `tests/`: automated tests.

## Reproducibility

Record dataset version/partition, archive checksum, preprocessing parameters, random seeds, software versions, train/validation/test boundaries and experiment outputs. Do not commit large data or secrets.

## Dataset attribution

Please follow the official IDD terms and citation requirements shown by the dataset provider before using or redistributing any data.