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
b("GPA: 3.587 | Dean's List; President's List (2x); Phi Theta Kappa | ACT: 34 | Convocation Speaker (August 2026)")

section("EXPERIENCE")
role("Accounting Assistant (Incoming), Michele A. Bourcy Nelson, CPA", "Lakeland, FL | January 2027")
role("Finance &amp; Operations Intern (Incoming), The Mission of Winter Haven", "Winter Haven, FL | Spring 2027")
role("Personal Banker, Wells Fargo", "Lakeland, FL | May 2026 - October 2026")
b("Opened 25-40 accounts and submitted 12-17 loan applications per month for consumer and business clients, including C-corps, LLCs and nonprofits")
b("Served 50-70 clients weekly on deposit, credit and loan products; made 4-7 referrals per month to specialists")
b("Processed deposits, withdrawals, check cashing, wires and foreign currency orders; completed compliance training in fraud prevention and BSA/AML")
role("Coordinator, My Brother's Keeper (OPS, Part-Time), Polk State College", "Lakeland, FL | May 2025 - May 2026")
b("Ran daily operations and inventory for a program supplying 100+ underserved students weekly with school supplies, food and toiletries")
b("Organized monthly 2-hour educational events with 70-90 attendees")
role("Accounting Intern, Podell, Schwartz, Schechter &amp; Banfield, LLP", "New York, NY | Full-Time | Jan 2024 - Aug 2024")
b("Led a 5-person team that corrected billing records and closed out 130+ client billables, migrating 63%+ of client accounts off the firm's legacy AS400 system")
b("Prepared invoices, posted and matched payments, and tracked accounts receivable for 700+ of the firm's 900+ clients")
role("Pharmacy Technician (Part-Time), CVS Pharmacy", "Pelham, NY | Jan 2024 - Aug 2024")

section("RESEARCH")
role("\"How Rising Interest Rates Reshape Regional Bank Lending Strategies\"", "Co-author with Dr. Austin Zekeri, DBA, Polk State College | 2025 - 2026")
b("Built a bank-level panel dataset from FDIC Call Report, FRED and 10-K data (2015-2024); estimated fixed-effects regressions and tested them across a six-specification robustness table")
b("Key finding: regional banks offset rising-rate pressure by repricing products, including higher loan APRs, higher CD minimums and modest fee increases")

section("ENTREPRENEURSHIP &amp; PROJECTS")
role("Founder, PulmoSentinel (Healthcare AI Startup)", "Remote | 2026 - Present")
b("Built a pulmonary nodule follow-up platform (React, Vite, Supabase, Vercel) and launched a pilot in April 2026")
b("Placed 26th of 531 ventures from 160+ institutions in the Texas A&amp;M AI Venture Velocity Challenge")
role("Builder, Eagles FLY (Financial Literacy for Young Adults)", "Web platform with 15 interactive tools for investing, loans and budgeting")

section("PROGRAMS, LEADERSHIP &amp; SERVICE")
b("SEO Career, Investment Banking Track (AIIB Fellow); McKinsey Forward Scholar; JPMorganChase Career.edYOU Academy, Graduate (2026); Aspire Leaders Program, Aspire Institute (Cohort 4, 2026)")
b("Wells Fargo Global Career Accelerator: 3rd of 4,700+ participants across 270 universities")
b("Founder, Financial Management Association chapter, Polk State College: led the launch and grew it to 35 members, then handed leadership to student officers")
b("Founder, FUSE Forward: designed a Foundation-funded laptop-access program for Pell-eligible students; presented an executive brief and ROI tracking framework to the Dean of Workforce Education")
b("Former President and Vice President, FBLA chapter (state-level qualifier); Junior Achievement Financial Literacy Student Ambassador and Program Volunteer; FIFA World Cup 2026 Reserve Volunteer")

section("SKILLS, TRAINING &amp; CERTIFICATIONS")
S.append(Paragraph(
 "<b>Training:</b> Wall Street Prep (SEO AIIB track, in progress); Forage job simulations: J.P. Morgan, Bank of America and Citi Investment Banking, Goldman Sachs Risk, Wells Fargo Commercial Banking<br/>"
 "<b>Certificates:</b> Yale (Financial Markets); Wharton (Finance &amp; Quantitative Modeling for Analysts); Columbia (Fundamentals of Quantitative Financial Modeling)<br/>"
 "<b>Industry engagement:</b> KKR \"See Yourself Here\" series: Global Client Solutions, Real Assets, Capital Markets, Public vs. Private Credit (October 2026); Perella Weinberg Partners, \"An Inside Look at Restructuring\"<br/>"
 "<b>Technical:</b> Excel (advanced); PowerPoint; SQL (fundamentals); AS400; panel regression; FDIC Call Report and 10-K analysis<br/>"
 "<b>Languages:</b> Trilingual in English, Portuguese and Spanish", body_s))

SimpleDocTemplate(sys.argv[1], pagesize=letter, leftMargin=0.5*inch, rightMargin=0.5*inch, topMargin=0.4*inch, bottomMargin=0.4*inch,
                  title="Ryan Brunorio Resume", author="Ryan Brunorio").build(S)
