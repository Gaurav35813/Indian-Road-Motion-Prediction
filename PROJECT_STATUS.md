# Project Status

Last updated: 2026-12-27

## Current state

- [x] Public GitHub repository created and verified.
- [x] Research scope and initial directory structure documented.
- [x] Dataset governance and held-out test policy documented.
- [x] Read-only dataset inventory script added.
- [ ] Download IDD Temporal Train Part II.
- [ ] Download IDD Temporal Val.
- [ ] Inventory the user's existing IDD Temporal Test Part II.
- [ ] Verify actual annotation schema, frame ordering and sequence grouping.
- [ ] Decide whether IDD Temporal supports the required identity-level trajectory supervision or whether another tracking/trajectory dataset is needed.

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

## Important research risks

1. IDD Temporal is described as nearby frames around IDD segmentation/detection images; do not assume it is a continuous, identity-annotated video dataset.
2. Detection/segmentation annotations do not automatically provide persistent object IDs.
3. Trajectory prediction needs temporally ordered observations with identity-consistent tracks and future ground truth.
4. Collision-risk classification needs explicit event/conflict labels or a clearly documented proxy definition.
5. Image coordinates cannot be interpreted as metric distance/speed without calibration and suitable geometric assumptions.
6. Test Part II must remain untouched until final evaluation.

## Next action

Download Train Part II and Validation from the official portal, then run the inventory script on each extracted directory. Inspect the existing Test Part II in the same way without using it for model development.

## Change log

### 2026-12-27
- Initialized repository scaffold.
- Documented dataset split policy, research pipeline, risks and next steps.
