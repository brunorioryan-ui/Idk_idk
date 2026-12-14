import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, HRFlowable
FS = float(sys.argv[2]) if len(sys.argv) > 2 else 9.2
LD = FS * 1.22
F, FB = "Helvetica", "Helvetica-Bold"
name_s = ParagraphStyle("name", fontName=FB, fontSize=16, leading=19, alignment=TA_CENTER)
contact_s = ParagraphStyle("contact", fontName=F, fontSize=10, leading=13, alignment=TA_CENTER)
head_s = ParagraphStyle("head", fontName=FB, fontSize=10.8, leading=13, spaceBefore=5, spaceAfter=1)
body_s = ParagraphStyle("body", fontName=F, fontSize=FS, leading=LD)
job_s = ParagraphStyle("job", fontName=F, fontSize=FS, leading=LD, spaceBefore=3)
bullet_s = ParagraphStyle("bullet", fontName=F, fontSize=FS, leading=LD, leftIndent=12, bulletIndent=2)
S = []
def section(t):
    S.append(Paragraph(t, head_s)); S.append(HRFlowable(width="100%", thickness=0.6, spaceBefore=0, spaceAfter=2))
def role(t, r): S.append(Paragraph(f"<b>{t}</b> | {r}", job_s))
def b(t): S.append(Paragraph(t, bullet_s, bulletText="•"))

S.append(Paragraph("RYAN BRUNORIO", name_s))
S.append(Paragraph("Lakeland, FL | (813) 858-8374 | brunorioryan@gmail.com", contact_s))

section("EDUCATION")
role("Polk State College, B.A.S. in Supervision and Management", "Lakeland, FL | Expected May 2029")
b("Concentration: Business Administration")
role("Polk State College, Associate in Arts", "Lakeland, FL | Completed Summer 2026")
b("GPA: 3.587 | ACT: 34 | Phi Theta Kappa; Dean's List; President's List (2x); Convocation Speaker (2026)")

section("FINANCE PROGRAMS")
b("<b>SEO Career, Investment Banking Track (AIIB Fellow):</b> selected for SEO's investment banking program; completing Wall Street Prep financial modeling and valuation training")
b("<b>Wells Fargo Global Career Accelerator:</b> placed 3rd of 4,700+ participants across 270 universities")
b("McKinsey Forward Scholar; JPMorganChase Career.edYOU Academy, Graduate (2026); Aspire Leaders Program (Cohort 4, 2026)")

section("EXPERIENCE")
role("Accounting Assistant (Incoming), Michele A. Bourcy Nelson, CPA", "Lakeland, FL | January 2027")
role("Finance &amp; Operations Intern (Incoming), The Mission of Winter Haven", "Winter Haven, FL | Spring 2027")
role("Personal Banker, Wells Fargo", "Lakeland, FL | May 2026 - October 2026")
b("Submitted 12-17 loan applications and opened 25-40 accounts per month for consumer and business clients, including C-corps, LLCs and nonprofits")
b("Advised 50-70 clients weekly on deposit, credit and loan products; referred 4-7 per month to lending and investment specialists")
role("Accounting Intern, Podell, Schwartz, Schechter &amp; Banfield, LLP", "New York, NY | Jan 2024 - Aug 2024")
b("Led a 5-person team that corrected billing records and closed out 130+ client billables, moving more than 63% of client accounts off the firm's legacy AS400 system")
b("Prepared invoices, posted and matched payments, and tracked accounts receivable for 700+ of the firm's 900+ clients")
role("Coordinator (Part-Time), My Brother's Keeper, Polk State College", "Lakeland, FL | May 2025 - May 2026")
b("Ran daily operations and inventory for a program supplying 100+ underserved students weekly; organized monthly events for 70-90 attendees")

section("RESEARCH")
role("\"How Rising Interest Rates Reshape Regional Bank Lending Strategies\"", "Co-author with Dr. Austin Zekeri | 2025 - 2026")
b("Built a bank-level panel dataset from FDIC Call Report, FRED and 10-K data (2015-2024); estimated fixed-effects regressions and tested them across a six-specification robustness table")
b("Found that regional banks offset rising-rate pressure by repricing products: higher loan APRs, higher CD minimums and modest fee increases")

section("LEADERSHIP &amp; ENTREPRENEURSHIP")
b("<b>Founder, Financial Management Association chapter, Polk State College:</b> launched it and grew it to 35 members, then handed leadership to student officers")
b("<b>Founder, PulmoSentinel (healthcare AI startup, 2026 - Present):</b> built and launched a pilot platform in April 2026; placed 26th of 531 ventures in the Texas A&amp;M AI Venture Velocity Challenge")
b("Former President and Vice President, FBLA chapter (state-level qualifier)")

section("SKILLS")
S.append(Paragraph(
 "<b>Technical:</b> Excel (advanced); PowerPoint; SQL (fundamentals); financial statement and 10-K analysis; FDIC Call Report data; panel regression<br/>"
 "<b>Languages:</b> Trilingual in English, Portuguese and Spanish", body_s))

SimpleDocTemplate(sys.argv[1], pagesize=letter, leftMargin=0.5*inch, rightMargin=0.5*inch, topMargin=0.4*inch, bottomMargin=0.4*inch,
                  title="Ryan Brunorio Resume - Investment Banking", author="Ryan Brunorio").build(S)
