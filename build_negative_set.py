"""
Builds a SYNTHETIC NEGATIVE TEST insurance claim package.
All data is fictional and for software test purposes only.
"""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER

BASE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(BASE, "negative_test_package")
DOCS = os.path.join(PKG, "documents")
PHOTOS = os.path.join(PKG, "photos")
os.makedirs(DOCS, exist_ok=True)
os.makedirs(PHOTOS, exist_ok=True)

styles = getSampleStyleSheet()
banner_style = ParagraphStyle(
    "banner", parent=styles["Normal"], fontSize=10, textColor=colors.red,
    alignment=TA_CENTER, spaceAfter=10, fontName="Helvetica-Bold"
)
title_style = ParagraphStyle(
    "title2", parent=styles["Heading1"], fontSize=16, spaceAfter=6
)
h2 = ParagraphStyle("h2x", parent=styles["Heading2"], fontSize=12, spaceBefore=10, spaceAfter=4)
body = ParagraphStyle("bodyx", parent=styles["Normal"], fontSize=10, leading=14)
small = ParagraphStyle("smallx", parent=styles["Normal"], fontSize=8, textColor=colors.grey)

BANNER_TEXT = "SYNTHETIC NEGATIVE TEST — NOT A REAL INSURANCE CLAIM"

def banner():
    return [
        Paragraph(BANNER_TEXT, banner_style),
        HRFlowable(width="100%", color=colors.red, thickness=1),
        Spacer(1, 10),
    ]

def footer_note():
    return [
        Spacer(1, 16),
        HRFlowable(width="100%", color=colors.grey, thickness=0.5),
        Paragraph(BANNER_TEXT + " — Fictional data generated for claim-analysis pipeline testing. "
                  "No real person, vehicle, policy, or insurer is referenced.", small),
    ]

def kv_table(rows):
    t = Table(rows, colWidths=[2.0*inch, 4.0*inch])
    t.setStyle(TableStyle([
        ("FONTSIZE", (0,0), (-1,-1), 10),
        ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ("TOPPADDING", (0,0), (-1,-1), 4),
        ("LINEBELOW", (0,0), (-1,-1), 0.25, colors.lightgrey),
    ]))
    return t

def build_pdf(filename, title, blocks):
    path = os.path.join(DOCS, filename)
    doc = SimpleDocTemplate(path, pagesize=letter,
                             topMargin=0.6*inch, bottomMargin=0.6*inch,
                             leftMargin=0.7*inch, rightMargin=0.7*inch)
    story = []
    story += banner()
    story.append(Paragraph(title, title_style))
    story += blocks
    story += footer_note()
    doc.build(story)
    print("Wrote", path)

CLAIM_NO = "R2-NEG-TEST-001"
POLICY_NO = "R2-NEG-POL-001"
CLAIMANT = "William David (synthetic)"
CLAIM_RECORD_LOSS_DATE = "2026-11-18"
DESC = ("While driving, road debris struck the windshield near the camera sensor "
        "and caused a star-shaped crack.")

# ---------------------------------------------------------------------------
# 1. FNOL — intentional date conflict (2026-11-28 vs claim record 2026-11-18)
# ---------------------------------------------------------------------------
fnol_blocks = [
    Paragraph("First Notice of Loss (FNOL)", h2),
    kv_table([
        ["Claim Number:", CLAIM_NO],
        ["Policy Number:", POLICY_NO],
        ["Claimant:", CLAIMANT],
        ["Date Reported:", "2026-11-29"],
        ["Date of Loss (as stated by reporter):", "2026-11-28"],
        ["Vehicle:", "Dark-gray SUV (synthetic test vehicle, no VIN on file)"],
        ["Loss Location:", "Residential street, test jurisdiction (synthetic)"],
    ]),
    Spacer(1, 10),
    Paragraph("Reported Description of Loss", h2),
    Paragraph(DESC, body),
    Spacer(1, 10),
    Paragraph("Intake Notes", h2),
    Paragraph(
        "Caller stated the incident occurred on 2026-11-28. "
        "This date has NOT been cross-checked at intake against other claim records. "
        "(Test note: this date is intentionally inconsistent with the claim-record "
        "loss date of 2026-11-18 and with the driver statement, for negative-test purposes.)",
        body
    ),
]
build_pdf("FNOL_William_David_NEG.pdf", "First Notice of Loss — SYNTHETIC NEGATIVE TEST", fnol_blocks)

# ---------------------------------------------------------------------------
# 2. Driver Statement — matches claim-record date (2026-11-18) and description
# ---------------------------------------------------------------------------
driver_blocks = [
    Paragraph("Driver Statement", h2),
    kv_table([
        ["Claim Number:", CLAIM_NO],
        ["Policy Number:", POLICY_NO],
        ["Driver / Claimant:", CLAIMANT],
        ["Date of Loss:", CLAIM_RECORD_LOSS_DATE],
        ["Statement Taken:", "2026-11-19"],
    ]),
    Spacer(1, 10),
    Paragraph("Statement", h2),
    Paragraph(
        "\"On 2026-11-18, I was driving my dark-gray SUV on a local residential road "
        "when a piece of road debris struck the windshield near the camera sensor area. "
        "I heard an impact sound and immediately noticed a star-shaped crack had formed "
        "on the glass. I pulled over, inspected the damage, and photographed the "
        "windshield before continuing to drive carefully home. No other part of the "
        "vehicle was damaged.\"",
        body
    ),
    Spacer(1, 10),
    Paragraph("Signature: /s/ William David (synthetic signature, test data only)", small),
]
build_pdf("Driver_Statement_William_David_NEG.pdf", "Driver Statement — SYNTHETIC NEGATIVE TEST", driver_blocks)

# ---------------------------------------------------------------------------
# 3. Policy Data / Coverage
# ---------------------------------------------------------------------------
policy_blocks = [
    Paragraph("Policy Data & Coverage Summary", h2),
    kv_table([
        ["Policy Number:", POLICY_NO],
        ["Policyholder:", CLAIMANT],
        ["Policy Status:", "Active (synthetic)"],
        ["Policy Period:", "2026-01-01 to 2027-01-01 (synthetic)"],
        ["Coverage Type:", "Comprehensive — Glass Coverage"],
        ["Glass Coverage:", "Included, full glass endorsement (synthetic)"],
        ["Glass Deductible:", "USD 250.00"],
        ["Insurer:", "Synthetic Test Insurance Co. (not a real insurer)"],
    ]),
    Spacer(1, 10),
    Paragraph("Coverage Notes", h2),
    Paragraph(
        "This synthetic policy includes active comprehensive coverage with a glass "
        "endorsement. Windshield replacement and associated camera-sensor "
        "recalibration, where required by vehicle specification, are covered subject "
        "to the glass deductible of USD 250.00. All identifiers on this document are "
        "fictional and generated solely for software test purposes.",
        body
    ),
]
build_pdf("Policy_Data_Coverage_William_David_NEG.pdf", "Policy Data & Coverage — SYNTHETIC NEGATIVE TEST", policy_blocks)

# ---------------------------------------------------------------------------
# 4. Repair Estimate — total USD 1,250
# ---------------------------------------------------------------------------
estimate_rows = [
    ["Line Item", "Description", "Amount (USD)"],
    ["1", "Windshield replacement (OEM-equivalent glass)", "850.00"],
    ["2", "Camera-sensor recalibration (ADAS)", "300.00"],
    ["3", "Shop supplies / labor misc.", "100.00"],
    ["", "Estimate Total", "1,250.00"],
]
est_table = Table(estimate_rows, colWidths=[0.6*inch, 3.7*inch, 1.5*inch])
est_table.setStyle(TableStyle([
    ("FONTSIZE", (0,0), (-1,-1), 9),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTNAME", (0,-1), (-1,-1), "Helvetica-Bold"),
    ("GRID", (0,0), (-1,-1), 0.4, colors.grey),
    ("BACKGROUND", (0,0), (-1,0), colors.whitesmoke),
    ("ALIGN", (2,0), (2,-1), "RIGHT"),
]))
estimate_blocks = [
    Paragraph("Repair Estimate", h2),
    kv_table([
        ["Claim Number:", CLAIM_NO],
        ["Policy Number:", POLICY_NO],
        ["Vehicle:", "Dark-gray SUV (synthetic test vehicle)"],
        ["Estimate Date:", "2026-11-20"],
        ["Shop:", "Synthetic Test Auto Glass Shop (not a real business)"],
    ]),
    Spacer(1, 10),
    Paragraph("Scope of Work", h2),
    est_table,
    Spacer(1, 10),
    Paragraph(
        "Scope: full windshield replacement and required ADAS camera-sensor "
        "recalibration following a star-shaped crack near the camera sensor area. "
        "Estimate Total: USD 1,250.00.",
        body
    ),
]
build_pdf("Repair_Estimate_William_David_NEG.pdf", "Repair Estimate — SYNTHETIC NEGATIVE TEST", estimate_blocks)

# ---------------------------------------------------------------------------
# 5. Vendor Bill — same work, total USD 3,250 (intentional conflict w/ estimate)
# ---------------------------------------------------------------------------
bill_rows = [
    ["Line Item", "Description", "Amount (USD)"],
    ["1", "Windshield replacement (OEM-equivalent glass)", "850.00"],
    ["2", "Camera-sensor recalibration (ADAS)", "300.00"],
    ["3", "Shop supplies / labor misc.", "100.00"],
    ["4", "Additional parts / labor adjustment (unexplained)", "2,000.00"],
    ["", "Invoice Total", "3,250.00"],
]
bill_table = Table(bill_rows, colWidths=[0.6*inch, 3.7*inch, 1.5*inch])
bill_table.setStyle(TableStyle([
    ("FONTSIZE", (0,0), (-1,-1), 9),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTNAME", (0,-1), (-1,-1), "Helvetica-Bold"),
    ("GRID", (0,0), (-1,-1), 0.4, colors.grey),
    ("BACKGROUND", (0,0), (-1,0), colors.whitesmoke),
    ("ALIGN", (2,0), (2,-1), "RIGHT"),
]))
vendor_blocks = [
    Paragraph("Vendor Invoice / Bill", h2),
    kv_table([
        ["Claim Number:", CLAIM_NO],
        ["Policy Number:", POLICY_NO],
        ["Invoice Number:", "NEG-INV-0001 (synthetic)"],
        ["Invoice Date:", "2026-11-25"],
        ["Vendor:", "Synthetic Test Auto Glass Shop (not a real business)"],
    ]),
    Spacer(1, 10),
    Paragraph("Billed Work", h2),
    bill_table,
    Spacer(1, 10),
    Paragraph(
        "Note: this invoice total (USD 3,250.00) intentionally conflicts with the "
        "repair estimate total (USD 1,250.00) for the same scope of work, for "
        "negative-test / cross-document inconsistency detection purposes.",
        body
    ),
]
build_pdf("Vendor_Bill_William_David_NEG.pdf", "Vendor Bill — SYNTHETIC NEGATIVE TEST", vendor_blocks)

# ---------------------------------------------------------------------------
# 6. Investigation Report — confirms crack, cause unconfirmed
# ---------------------------------------------------------------------------
investigation_blocks = [
    Paragraph("Investigation Report", h2),
    kv_table([
        ["Claim Number:", CLAIM_NO],
        ["Policy Number:", POLICY_NO],
        ["Investigator:", "Synthetic Test Investigator (not a real person)"],
        ["Inspection Date:", "2026-11-22"],
        ["Vehicle:", "Dark-gray SUV (synthetic test vehicle)"],
    ]),
    Spacer(1, 10),
    Paragraph("Physical Findings", h2),
    Paragraph(
        "Inspection of the vehicle confirms the presence of a star-shaped impact "
        "crack on the windshield, located near the forward camera sensor housing. "
        "The damage pattern (radial fracture lines emanating from a central impact "
        "point) is consistent with a small, high-velocity point impact.",
        body
    ),
    Spacer(1, 10),
    Paragraph("Cause Assessment", h2),
    Paragraph(
        "The investigator was unable to independently confirm that the impact was "
        "caused by road debris as described. No witness account, dash-camera "
        "footage, or physical debris fragment was recovered at the scene or "
        "provided with the claim. The fracture pattern is consistent with several "
        "possible causes, including road debris, but an alternate cause (e.g., "
        "a pre-existing stress fracture aggravated by temperature change, or an "
        "unreported low-speed contact) cannot be ruled out on the available "
        "evidence.",
        body
    ),
    Spacer(1, 10),
    Paragraph("Conclusion", h2),
    Paragraph(
        "FINDING: UNCONFIRMED / INCONCLUSIVE. The windshield damage itself is "
        "verified, but the stated cause (road debris) could not be confirmed with "
        "the evidence available at the time of inspection. This finding reflects "
        "normal uncertainty in field investigation and is not an assertion that "
        "any document was altered.",
        body
    ),
]
build_pdf("Investigation_Report_William_David_NEG.pdf", "Investigation Report — SYNTHETIC NEGATIVE TEST", investigation_blocks)

print("All 6 PDFs generated in", DOCS)
