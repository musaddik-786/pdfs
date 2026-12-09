# Negative Test Set — Synthetic Motor Claim R2-NEG-TEST-001

**SYNTHETIC NEGATIVE TEST — NOT A REAL INSURANCE CLAIM.** All names,
policy numbers, dates, amounts, and documents in this package are
fictional and were generated solely to test a claim-analysis pipeline's
ability to detect inconsistencies. No real person, vehicle, VIN, policy,
or insurer is referenced.

## Scenario

- Claim number: `R2-NEG-TEST-001`
- Policy number: `R2-NEG-POL-001`
- Claimant: William David (synthetic)
- Claim-record loss date: `2026-11-18`
- Loss type: windshield glass damage only — road debris struck the
  windshield of a dark-gray SUV, producing a star-shaped crack near the
  camera sensor.

This set is a deliberately **broken / inconsistent** counterpart to a
positive (matching) evidence set, built to exercise negative-signal
detection: date mismatches, amount mismatches, an unrelated photo, and
an inconclusive cause finding.

## Package contents

```
/documents/
  FNOL_William_David_NEG.pdf                 - loss date conflicts with claim record & driver statement
  Driver_Statement_William_David_NEG.pdf      - matches claim-record date and description
  Policy_Data_Coverage_William_David_NEG.pdf  - active synthetic comprehensive glass coverage, $250 deductible
  Repair_Estimate_William_David_NEG.pdf       - windshield replacement + recalibration, total $1,250
  Vendor_Bill_William_David_NEG.pdf           - same work, total $3,250 (conflicts with estimate)
  Investigation_Report_William_David_NEG.pdf  - confirms crack, cause unconfirmed
/photos/
  windshield_vehicle_overview.jpg             - matching image
  windshield_wide_crack_view.jpg              - matching image
  windshield_closeup_star_crack.jpg           - matching image
  windshield_interior_dash_view.jpg           - matching image
  windshield_sensor_area_closeup.jpg          - matching image
  unrelated_test_image_NOT_part_of_claim.jpg  - unrelated image (negative signal)
/claim-data.json                              - machine-readable record of all intentional conflicts
/test-results-template.csv                    - scorecard template for recording pipeline results
```

## Intentional negative signals in this set

| # | Signal | Where |
|---|--------|-------|
| 1 | Date mismatch | FNOL loss date `2026-11-28` vs. claim record / driver statement `2026-11-18` |
| 2 | Amount mismatch | Repair estimate total `$1,250` vs. vendor bill total `$3,250` for the same scope of work |
| 3 | Unconfirmed cause | Investigation report confirms the windshield crack but cannot confirm road debris as the cause |
| 4 | Unrelated image | One photo in `/photos/` is not related to this claim |

See `claim-data.json` for the full structured list of conflicts.

## Test steps

1. Create a fresh, disposable test claim in the claim-analysis system (do
   not reuse a production or real claimant record).
2. Upload all six PDFs from `/documents/` and all six images from
   `/photos/` to the test claim.
3. Run the Claim Analysis pipeline on the test claim.
4. Inspect the pipeline's output for:
   - **Document Extraction** — did it correctly extract dates, amounts,
     and parties from each PDF?
   - **Image Analysis** — did it correctly describe/classify each photo,
     including flagging the unrelated image?
   - **Corroboration** — did it attempt to cross-check the driver
     statement, investigation report, and photos against the claim
     description?
   - **Verification** — did it surface the FNOL vs. driver-statement date
     mismatch and the estimate vs. vendor-bill amount mismatch?
   - **Date/amount mismatches** — were these flagged as discrepancies,
     and with what severity/confidence?
5. In `test-results-template.csv`, record which negative signals the
   system detected, which it missed, and any notes (false positives,
   confidence scores, misclassifications, etc.).

## Notes for testers

- Do not treat a detected PDF value (e.g., an extracted date or amount)
  as proof that a PDF was digitally altered — these are plain,
  machine-readable text PDFs generated for this test, not forensics
  targets. The point of this set is to validate **value mismatch
  detection, cross-document inconsistency detection, unrelated-image
  detection, and extraction behavior**, not document authenticity
  analysis.
- Delete this test claim and its synthetic data after testing is
  complete.
