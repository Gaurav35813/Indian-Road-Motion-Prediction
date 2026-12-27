# Project Status

Last updated: 2026-12-27

## Current state

- [x] Public GitHub repository created and verified.
- [x] Research scope and initial directory structure documented.
- [x] Dataset governance and held-out test policy documented.
- [x] Read-only dataset inventory script added.
- [x] Decision: use the already-downloaded Test Part II for initial data-format inspection and pipeline smoke tests only.
- [ ] Inventory IDD Temporal Test Part II.
- [ ] Verify actual annotation schema, frame ordering and sequence grouping.
- [ ] Build a data loader against the verified structure.
- [ ] Run pipeline smoke tests on a small sample.
- [ ] Download IDD Temporal Train Part II and Validation when practical.
- [ ] Decide whether IDD Temporal supports identity-level trajectory supervision or whether another tracking/trajectory dataset is needed.

## Dataset status

User currently has IDD Temporal Test Part II only; training data has not yet been downloaded.

Official source: https://insaan.iiit.ac.in/datasets/

IDD Temporal partitions listed by the provider:
- Train Part I: 23.7 GB
- Train Part II: 21.1 GB
- Train Part III: 14.2 GB
- Train Part IV: 12.1 GB
- Validation: 9.6 GB
- Test Part I: 10.8 GB
- Test Part II: 7.8 GB

These sizes are provider-listed figures and may change. Download requires provider account/login and acceptance of dataset terms.

## Test Part II usage boundary

Test Part II may be used now for:
- inspecting archive layout and annotation formats;
- checking image decoding, file paths and sequence parsing;
- running a small end-to-end software smoke test to catch implementation errors.

Do not use Test Part II to:
- train model weights;
- choose architectures, thresholds, hyperparameters or preprocessing based on performance;
- repeatedly compare models or optimize results;
- report final generalization metrics.

Because repeated development decisions informed by a test set can cause test leakage, once it has been used for substantive model or parameter selection it must not be presented as an untouched final test set. Final evaluation should use a separate, properly held-out partition or dataset with a documented protocol.

## Important research risks

1. IDD Temporal is described as nearby frames around IDD segmentation/detection images; do not assume it is a continuous, identity-annotated video dataset.
2. Detection/segmentation annotations do not automatically provide persistent object IDs.
3. Trajectory prediction needs temporally ordered observations with identity-consistent tracks and future ground truth.
4. Collision-risk classification needs explicit event/conflict labels or a clearly documented proxy definition.
5. Image coordinates cannot be interpreted as metric distance/speed without calibration and suitable geometric assumptions.

## Next action

Run the inventory script on the existing Test Part II. Share the resulting JSON and a few representative directory/file names. Inspect structure only; do not train or tune on this partition. Then implement the loader and smoke tests. Download Train Part II and Validation later for actual model training and model selection.

## Change log

### 2026-12-27
- Initialized repository scaffold.
- Documented dataset split policy, research pipeline, risks and next steps.
- Approved Test Part II for limited data inspection and pipeline smoke tests, not model training or tuning.
