from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

PAGE_W, PAGE_H = A4
MARGIN = 12.5 * mm

DARK      = colors.HexColor("#1a1a2e")
ACCENT    = colors.HexColor("#2563eb")
MID       = colors.HexColor("#374151")
LIGHT     = colors.HexColor("#6b7280")
RULE_CLR  = colors.HexColor("#2563eb")

def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=8.5, leading=12,
                textColor=MID, spaceAfter=0, spaceBefore=0)
    base.update(kw)
    return ParagraphStyle(name, **base)

name_style      = S("name",      fontName="Helvetica-Bold", fontSize=20,
                     textColor=DARK, leading=24, alignment=TA_CENTER)
tagline_style   = S("tagline",   fontName="Helvetica-Bold", fontSize=8.6,
                     textColor=ACCENT, alignment=TA_CENTER, leading=11)
contact_style   = S("contact",   fontSize=7.8, textColor=LIGHT,
                     alignment=TA_CENTER, leading=11)
summary_style   = S("summary",   fontSize=8.2, leading=11.4,
                     textColor=MID, alignment=TA_JUSTIFY)
section_style   = S("section",   fontName="Helvetica-Bold", fontSize=8,
                     textColor=ACCENT, leading=10, spaceBefore=2)
job_title_style = S("jobtitle",  fontName="Helvetica-Bold", fontSize=8.8,
                     textColor=DARK, leading=11)
bullet_style    = S("bullet",    fontSize=8.0, leading=10.5, leftIndent=9,
                     firstLineIndent=-7, textColor=MID, alignment=TA_JUSTIFY)
proj_name_style = S("projname",  fontName="Helvetica-Bold", fontSize=8.5,
                     textColor=DARK, leading=11)
proj_body_style = S("projbody",  fontSize=8, leading=10.4,
                     textColor=MID, alignment=TA_JUSTIFY)
skill_label     = S("skilllbl",  fontName="Helvetica-Bold", fontSize=8,
                     textColor=DARK, leading=10.4)
skill_val       = S("skillval",  fontSize=8, textColor=MID, leading=10.4)
cert_style      = S("cert",      fontSize=8, textColor=MID, leading=10.4)
date_style      = S("date",      fontSize=7.8, textColor=LIGHT,
                     alignment=TA_RIGHT, leading=11)

def section_header(title):
    return [
        Spacer(1, 2),
        Paragraph(title.upper(), section_style),
        HRFlowable(width="100%", thickness=0.6, color=RULE_CLR,
                   spaceAfter=3, spaceBefore=1),
    ]

def two_col_row(left_par, right_par):
    t = Table([[left_par, right_par]], colWidths=["68%", "32%"])
    t.setStyle(TableStyle([
        ("VALIGN",    (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING",  (0,0), (-1,-1), 0),
        ("RIGHTPADDING", (0,0), (-1,-1), 0),
        ("TOPPADDING",   (0,0), (-1,-1), 0),
        ("BOTTOMPADDING",(0,0), (-1,-1), 1),
    ]))
    return t

def job_row(title, company_date):
    return two_col_row(Paragraph(title, job_title_style),
                       Paragraph(company_date, date_style))

def proj_row(name, date):
    return two_col_row(Paragraph(name, proj_name_style),
                       Paragraph(date, date_style))

def bullet(text):
    return Paragraph(f"\u2022 {text}", bullet_style)

def skill_row(label, value):
    data = [[Paragraph(label, skill_label), Paragraph(value, skill_val)]]
    t = Table(data, colWidths=["22%", "78%"])
    t.setStyle(TableStyle([
        ("VALIGN",    (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING",  (0,0), (-1,-1), 0),
        ("RIGHTPADDING", (0,0), (-1,-1), 2),
        ("TOPPADDING",   (0,0), (-1,-1), 0),
        ("BOTTOMPADDING",(0,0), (-1,-1), 1.5),
    ]))
    return t

def tools_line(text):
    return Paragraph(
        f"<font color='#6b7280'><i>{text}</i></font>", proj_body_style)

GAP = 1.6

story = []
story.append(Spacer(1, 1))
story.append(Paragraph("MUBASHIR NAEEM JANJUA", name_style))
story.append(Spacer(1, 1))
story.append(Paragraph(
    "AI Automation Developer  \u00b7  LLM Agents  \u00b7  Voice &amp; SMS Automation  \u00b7  "
    "CRM Integrations", tagline_style))
story.append(Spacer(1, 2))
story.append(Paragraph(
    "mubashirnaeemj@gmail.com  \u00b7  Karachi, Pakistan  \u00b7  +92 330 381 8395  \u00b7  "
    "<a href='https://www.linkedin.com/in/mubashir-naeem-251595280/'>LinkedIn</a>  \u00b7  "
    "<a href='https://github.com/mubashirnaeemj'>GitHub</a>  \u00b7  "
    "<a href='https://mubashir-naeem-janjua.lovable.app'>Portfolio</a>",
    contact_style))
story.append(Spacer(1, 4))
story.append(HRFlowable(width="100%", thickness=1.2, color=DARK,
                         spaceAfter=3, spaceBefore=0))

# ---------------------------------------------------------------- SUMMARY
story += section_header("Professional Summary")
story.append(Paragraph(
    "AI Automation Developer and BS Artificial Intelligence graduate (SMIU) building production AI "
    "systems at Axioware since January 2026: LLM agents, voice and SMS automation, CRM integrations "
    "(Salesforce, Monday.com) and FastAPI, Celery and PostgreSQL backends. Built much of the backend "
    "behind 5,400+ AI calls to Salesforce leads and an AI sponsorship-matching SaaS, and delivered n8n "
    "systems running for a real estate company and a clinic. Final-year project: a medical-imaging "
    "web app (DenseNet121, 93% test accuracy, Flask + MySQL).",
    summary_style))

# ------------------------------------------------------------- EXPERIENCE
story += section_header("Professional Experience")
story.append(job_row("AI Automation Developer \u2014 Axioware", "Jan 2026 \u2013 Present"))
story.append(Spacer(1, 2))

story.append(bullet(
    "<b>AI Calling &amp; Call-Scoring Platform</b> (FastAPI, Celery, PostgreSQL, React; Mar 2026 "
    "\u2013 Present): built much of the scheduling, dispatch and data layer behind 5,400+ ElevenLabs "
    "calls to 1,577 Salesforce leads (peak 1,275 in one day), synced to Salesforce and Google Sheets, "
    "with an LLM rubric pipeline that scores sales calls (faster-whisper, Claude/OpenAI). Built an AI "
    "invoice workflow end to end: PDF/image upload, OpenAI extraction, user review, Google Sheets "
    "append and Dropbox receipt storage."))
story.append(Spacer(1, GAP))
story.append(bullet(
    "<b>AI SMS Receptionist for a Clinic</b> (n8n, Zurili API, Supabase, Claude; Nov \u2013 Dec 2026): "
    "5-workflow system with an agent that books, reschedules and cancels appointments by SMS, with "
    "timezone handling, conversation summaries, an exact-time slot-capacity check, human handoff, "
    "missed-appointment reminders, automatic API-token renewal and email error alerts; tested by "
    "replaying historical patient conversations and handed over with written documentation."))
story.append(Spacer(1, GAP))
story.append(bullet(
    "<b>MAVLIT, AI Sponsorship Matching SaaS</b> (FastAPI, PostgreSQL + pgvector, LLMs; Jul \u2013 Oct "
    "2026): built the backend: hard filters, pgvector shortlist and LLM 0\u2013100 match scoring, AI pitch "
    "and rate-estimate generation, and Apify, YouTube and Apollo enrichment pipelines feeding a 3,600+ "
    "brand database, with per-user LLM and scraping caps. Connected the React frontend through a "
    "secured proxy. Beta product."))
story.append(Spacer(1, GAP))
story.append(bullet(
    "<b>SF Voice AI</b> (Electron, Deepgram, Claude; May 2026): prototype desktop call coach that "
    "captures the rep and the lead on separate audio streams, transcribes live with Deepgram, suggests "
    "replies with Claude and looks up the lead in Salesforce by phone number."))
story.append(Spacer(1, GAP))
story.append(bullet(
    "<b>AI Call &amp; SMS Automation System</b> (n8n, ElevenLabs, Twilio, Claude; Apr 2026): built alone "
    "for a real estate company and live in production: 5 workflows (about 77 nodes) for inbound call "
    "routing by business hours, outbound calls from 242 local-presence numbers, a Claude SMS agent "
    "that qualifies sellers, Calendly booking, and Claude scoring of every AI call to Google Sheets "
    "and Salesforce."))
story.append(Spacer(1, GAP))
story.append(bullet(
    "<b>Google Sheets / Monday.com Two-Way Sync</b> (Apps Script, GraphQL): fills sheet rows from "
    "Monday lead IDs and pushes edits back with GraphQL mutations, with batching, retries and a custom "
    "menu for non-technical users."))

# -------------------------------------------------------------- EDUCATION
story += section_header("Education")

edu_data = [
    [Paragraph("<b>SMIU, Karachi</b> \u2014 BS Artificial Intelligence (CGPA: 3.05)", skill_val),
     Paragraph("Feb 2022 \u2013 Jan 2026", date_style)],
    [Paragraph("Government Islamia Degree College, Karachi \u2014 FSC in Computer Science", skill_val),
     Paragraph("Sep 2019 \u2013 Aug 2021", date_style)],
]
edu_t = Table(edu_data, colWidths=["72%", "28%"])
edu_t.setStyle(TableStyle([
    ("VALIGN",    (0,0), (-1,-1), "TOP"),
    ("LEFTPADDING",  (0,0), (-1,-1), 0),
    ("RIGHTPADDING", (0,0), (-1,-1), 0),
    ("TOPPADDING",   (0,0), (-1,-1), 0),
    ("BOTTOMPADDING",(0,0), (-1,-1), 1.5),
]))
story.append(edu_t)

# --------------------------------------------------------------- PROJECTS
story += section_header("Projects")

story.append(KeepTogether([
    proj_row("AI-Based Ulcer Classification System (Final Year Project)", "2025 \u2013 2026"),
    Paragraph(
        "Fine-tuned DenseNet121 in two phases on 8 GI endoscopy classes to 93% test accuracy (225/242 "
        "images, macro F1 0.93) and built a Flask + MySQL web app (doctor/admin roles) that rejects "
        "predictions under 65% confidence, shows Grad-CAM heatmaps, and emails a PDF report through an "
        "n8n webhook.",
        proj_body_style),
    tools_line(
        "TensorFlow/Keras \u00b7 DenseNet121 \u00b7 Grad-CAM \u00b7 Flask \u00b7 SQLAlchemy \u00b7 MySQL "
        "\u00b7 ReportLab \u00b7 n8n"),
]))

# ------------------------------------------------- DATA ANALYTICS PROJECTS
jp_head_tbl = Table([[
    Paragraph("DATA ANALYTICS PROJECTS", section_style),
    Paragraph("<a href='https://github.com/mubashirnaeemj/Data-Analytics-Projects'>"
              "<font color='#2563eb'>Code on GitHub</font></a>", date_style),
]], colWidths=["80%", "20%"])
jp_head_tbl.setStyle(TableStyle([
    ("VALIGN",       (0,0), (-1,-1), "BOTTOM"),
    ("LEFTPADDING",  (0,0), (-1,-1), 0),
    ("RIGHTPADDING", (0,0), (-1,-1), 0),
    ("TOPPADDING",   (0,0), (-1,-1), 0),
    ("BOTTOMPADDING",(0,0), (-1,-1), 0),
]))
jp_header = [Spacer(1, 3), jp_head_tbl,
             HRFlowable(width="100%", thickness=0.6, color=RULE_CLR,
                        spaceAfter=3, spaceBefore=1)]

def data_project(name, tools, points):
    return [proj_row(name, tools)] + [bullet(p) for p in points]

story.append(KeepTogether(jp_header + data_project(
    "Retail Sales Dashboard", "Power BI \u00b7 Tableau",
    ["Built the same interactive dashboard of retail sales in both tools using 99,457 sales records from 10 malls.",
     "Showed sales by mall, category, gender and month, plus payment methods, with key totals and filters.",
     "<b>Key finding:</b> Clothing brought in 45% of revenue, and just two malls about 40%."])))
story.append(Spacer(1, 2))
story.append(KeepTogether(data_project(
    "PS4 Game Sales Analysis", "Python \u00b7 pandas \u00b7 Matplotlib \u00b7 Seaborn",
    ["Studied sales of 1,034 games to find the best-selling genres and publishers across world regions.",
     "Cleaned missing data and created 8 charts to show trends and comparisons.",
     "<b>Key finding:</b> Action was the top genre (23.0% of sales) and Activision the top publisher."])))
story.append(Spacer(1, 2))
story.append(KeepTogether(data_project(
    "Flipkart Product Scraper", "Python \u00b7 Selenium \u00b7 pandas \u00b7 Excel",
    ["Automated the collection of 40 watch listings (name, price, discount) from Flipkart into Excel."])))

# ----------------------------------------------------------------- SKILLS
story += section_header("Skills")

story.append(skill_row("Backend & Data:",
    "Python \u00b7 SQL \u00b7 PostgreSQL \u00b7 pgvector \u00b7 MySQL \u00b7 FastAPI \u00b7 Flask \u00b7 Celery "
    "\u00b7 Redis \u00b7 SQLAlchemy \u00b7 REST and GraphQL APIs \u00b7 Webhooks"))
story.append(skill_row("AI & ML:",
    "Claude and OpenAI APIs \u00b7 LLM agents and tool calling \u00b7 Prompt engineering \u00b7 "
    "faster-whisper \u00b7 Deepgram \u00b7 TensorFlow/Keras \u00b7 Grad-CAM"))
story.append(skill_row("Integration & Automation:",
    "n8n \u00b7 Zapier \u00b7 Google Apps Script \u00b7 Salesforce \u00b7 ElevenLabs \u00b7 Twilio \u00b7 "
    "Calendly \u00b7 Monday.com \u00b7 GoHighLevel \u00b7 Zurili \u00b7 Google Sheets API"))
story.append(skill_row("Analytics & Frontend:",
    "pandas \u00b7 Power BI \u00b7 Tableau \u00b7 React \u00b7 TypeScript \u00b7 Tailwind \u00b7 Electron "
    "\u00b7 Selenium \u00b7 Git \u00b7 Railway"))

# ------------------------------------------------ CERTIFICATIONS & LEADERSHIP
cert_header = section_header("Certifications & Leadership")

cert_cell = [
    Paragraph(
        "<b>Google Data Analytics Professional Certificate</b> \u2014 Coursera, Feb 2025 "
        "(<a href='https://coursera.org/verify/professional-cert/QWMM3GLRPHDE'>"
        "<font color='#2563eb'>verify</font></a>)",
        cert_style),
    Spacer(1, 1),
    Paragraph(
        "<b>Certified Data Analytics Course Using AI</b> \u2014 Jawan Pakistan, "
        "Aug \u2013 Dec 2024",
        cert_style),
    Spacer(1, 1),
    Paragraph("<b>Intermediate SQL</b> \u2014 DataCamp, Oct 2024", cert_style),
]
lead_cell = Paragraph(
    "<b>AI Student Club (AISC)</b> \u2014 Lead Member, Nov 2024 \u2013 Feb 2025<br/>"
    "Led a 5-person team building a sign-language recognition system (task allocation, "
    "model-training pipeline, faculty presentation) and ran Python, SQL and ML workshops "
    "for 20+ students.",
    cert_style)

cl_t = Table([[cert_cell, lead_cell]], colWidths=["48%", "52%"])
cl_t.setStyle(TableStyle([
    ("VALIGN",    (0,0), (-1,-1), "TOP"),
    ("LEFTPADDING",  (0,0), (-1,-1), 0),
    ("RIGHTPADDING", (0,0), (-1,-1), 4),
    ("TOPPADDING",   (0,0), (-1,-1), 0),
    ("BOTTOMPADDING",(0,0), (-1,-1), 0),
]))
story.append(KeepTogether(cert_header + [cl_t]))

output_path = "CV.pdf"
doc = SimpleDocTemplate(
    str(output_path), pagesize=A4,
    leftMargin=MARGIN, rightMargin=MARGIN,
    topMargin=9 * mm, bottomMargin=8 * mm,
    title="Mubashir Naeem Janjua - CV",
    author="Mubashir Naeem Janjua",
)
doc.build(story)
print(f"PDF written to: {output_path}")