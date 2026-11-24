import os
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def add_code_block(doc, code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.5)
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(code_text)
    run.font.name = "Consolas"
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(30, 41, 59)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def add_callout(doc, title, text, bg_hex="EFF6FF", border_color="3B82F6"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.5)
    cell = tbl.cell(0, 0)
    set_cell_background(cell, bg_hex)
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    
    # Left border styling
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    
    run_t = p.add_run(f"📌 {title}\n")
    run_t.bold = True
    run_t.font.name = "Segoe UI"
    run_t.font.size = Pt(10.5)
    run_t.font.color.rgb = RGBColor(30, 58, 138)
    
    run_b = p.add_run(text)
    run_b.font.name = "Segoe UI"
    run_b.font.size = Pt(9.5)
    run_b.font.color.rgb = RGBColor(51, 65, 85)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def create_handoff_docx(output_path):
    doc = Document()
    
    # Page Margins
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)
    
    # Header Title
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(2)
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = title_p.add_run("CogniTrack AI — VM Deployment & Handoff Guide")
    run_title.bold = True
    run_title.font.name = "Segoe UI"
    run_title.font.size = Pt(22)
    run_title.font.color.rgb = RGBColor(15, 23, 42)
    
    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_before = Pt(0)
    sub_p.paragraph_format.space_after = Pt(16)
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = sub_p.add_run("Standard Operating Procedure for Production Deployment on Linux Virtual Machines")
    run_sub.font.name = "Segoe UI"
    run_sub.font.size = Pt(11)
    run_sub.font.italic = True
    run_sub.font.color.rgb = RGBColor(100, 116, 139)
    
    # Notice Box: DEPLOYMENT_HANDOFF.md is in codebase
    add_callout(
        doc,
        "Documentation Notice: In-Repository Reference",
        "A full markdown version of this document is maintained directly in the codebase root as:\n"
        "-> DEPLOYMENT_HANDOFF.md\n"
        "Along with production configuration files: Dockerfile, docker-compose.yml, .dockerignore, and .env.example.\n"
        "The engineer can inspect DEPLOYMENT_HANDOFF.md directly on the server via terminal or markdown viewer.",
        bg_hex="ECFDF5",
        border_color="059669"
    )

    # 1. Executive Summary & Architecture
    h1 = doc.add_heading("1. Overview & System Architecture", level=1)
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(4)
    for r in h1.runs:
        r.font.name = "Segoe UI"
        r.font.size = Pt(14)
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.bold = True

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "CogniTrack AI is an assessment and research platform that quantifies cognitive load in real time during human-AI collaboration. "
        "The application architecture consists of:\n"
    )
    
    arch_bullets = [
        ("Unified Backend & Frontend Server: ", "FastAPI (Python 3.10) serves both REST API endpoints and static frontend assets (HTML, JS, CSS) from a single port (default: 8002). No standalone Node.js server is required in production."),
        ("Multi-Modal Telemetry Engine: ", "Captures high-frequency eye gaze (EAR, PERCLOS), facial action units, keystroke thinking pauses, and cursor dynamics using OpenCV, MediaPipe, and Tesseract OCR."),
        ("Machine Learning Inference: ", "Pre-trained XGBoost and LightGBM models evaluate multimodal telemetry windows to calculate Cognitive Load Index (CLI) scores."),
        ("State & Storage: ", "Local SQLite database (data/cognitrack.db) and CSV registries (users.csv, tasks_dataset.csv) persistent across restarts.")
    ]
    for bold_prefix, text in arch_bullets:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.line_spacing = 1.15
        bp.paragraph_format.space_after = Pt(2)
        r_b = bp.add_run(bold_prefix)
        r_b.bold = True
        r_b.font.name = "Segoe UI"
        r_b.font.size = Pt(10)
        r_t = bp.add_run(text)
        r_t.font.name = "Segoe UI"
        r_t.font.size = Pt(10)

    # 2. Handoff Package Checklist
    h2 = doc.add_heading("2. Project Handoff Package Checklist", level=1)
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(4)
    for r in h2.runs:
        r.font.name = "Segoe UI"
        r.font.size = Pt(14)
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.bold = True

    p = doc.add_paragraph(
        "When transferring the project files to the deployment engineer (via ZIP archive or Git repository), "
        "ensure sensitive and machine-specific directories are excluded to prevent OS library collisions and key leaks:"
    )
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)

    # Table of files
    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    col_widths = [Inches(1.8), Inches(1.1), Inches(3.6)]
    
    headers = ["Item / Directory", "Status", "Description & Reason"]
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = col_widths[i]
        set_cell_background(hdr_cells[i], "1E293B")
        set_cell_margins(hdr_cells[i], top=100, bottom=100, left=120, right=120)
        hp = hdr_cells[i].paragraphs[0]
        hrun = hp.add_run(title)
        hrun.bold = True
        hrun.font.name = "Segoe UI"
        hrun.font.size = Pt(9.5)
        hrun.font.color.rgb = RGBColor(255, 255, 255)

    checklist_items = [
        ("backend/ & frontend/", "INCLUDE ✅", "Core FastAPI server code, routing, and single-page application UI assets."),
        ("data/ & models/", "INCLUDE ✅", "Seed questions (tasks_dataset.csv), registered users, and ML model weights."),
        ("Dockerfile & docker-compose.yml", "INCLUDE ✅", "Container specifications with pre-configured Linux graphics dependencies."),
        (".env.example", "INCLUDE ✅", "Configuration template detailing all mandatory and optional environment keys."),
        ("DEPLOYMENT_HANDOFF.md", "INCLUDE ✅", "Complete markdown technical manual ready to read on the VM terminal."),
        ("venv/ or .venv/", "EXCLUDE ❌", "Machine-specific virtualenv. Windows binaries cannot execute on Linux."),
        ("node_modules/", "EXCLUDE ❌", "Heavy build dependencies not required; static assets are served by FastAPI."),
        (".env (with real keys)", "EXCLUDE ❌", "Never send production credentials in cleartext archives. Engineer creates local .env.")
    ]

    for item, status, desc in checklist_items:
        row = table.add_row()
        cells = row.cells
        for i, text in enumerate([item, status, desc]):
            cells[i].width = col_widths[i]
            set_cell_margins(cells[i], top=70, bottom=70, left=120, right=120)
            if "EXCLUDE" in status:
                set_cell_background(cells[i], "FEF2F2")
            else:
                set_cell_background(cells[i], "F8FAFC")
            cp = cells[i].paragraphs[0]
            crun = cp.add_run(text)
            crun.font.name = "Segoe UI"
            crun.font.size = Pt(9)
            if i == 0:
                crun.font.name = "Consolas"
            if i == 1:
                crun.bold = True
                crun.font.color.rgb = RGBColor(185, 28, 28) if "EXCLUDE" in status else RGBColor(21, 128, 61)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # 3. Why Docker is Recommended
    h3 = doc.add_heading("3. Containerization Rationale (Why Docker is Recommended)", level=1)
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(4)
    for r in h3.runs:
        r.font.name = "Segoe UI"
        r.font.size = Pt(14)
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.bold = True

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Deploying computer vision systems on bare Linux operating systems frequently results in runtime crashes due to "
        "missing graphics C-libraries. The included "
    )
    r_df = p.add_run("Dockerfile")
    r_df.font.name = "Consolas"
    p.add_run(" eliminates this by pre-installing ")
    r_libs = p.add_run("libgles2, libgl1, libegl1, libglib2.0-0, libgomp1, and tesseract-ocr")
    r_libs.font.name = "Consolas"
    p.add_run(" inside a standard Debian/Python 3.10 container, ensuring 100% reproducibility across AWS, GCP, Azure, and DigitalOcean.")

    # 4. Step-by-Step Deployment Guide
    h4 = doc.add_heading("4. Step-by-Step VM Deployment Execution", level=1)
    h4.paragraph_format.space_before = Pt(14)
    h4.paragraph_format.space_after = Pt(4)
    for r in h4.runs:
        r.font.name = "Segoe UI"
        r.font.size = Pt(14)
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.bold = True

    # Step A
    sa = doc.add_paragraph()
    sa.paragraph_format.space_before = Pt(6)
    sa.paragraph_format.space_after = Pt(2)
    ra_b = sa.add_run("Step 1: Install Docker & Docker Compose on the VM (Ubuntu 22.04 / 24.04)")
    ra_b.bold = True
    ra_b.font.name = "Segoe UI"
    ra_b.font.size = Pt(11)
    add_code_block(doc, "curl -fsSL https://get.docker.com -o get-docker.sh\nsudo sh get-docker.sh\nsudo usermod -aG docker $USER\nnewgrp docker")

    # Step B
    sb = doc.add_paragraph()
    sb.paragraph_format.space_before = Pt(6)
    sb.paragraph_format.space_after = Pt(2)
    rb_b = sb.add_run("Step 2: Transfer Archive & Configure Environment Variables")
    rb_b.bold = True
    rb_b.font.name = "Segoe UI"
    rb_b.font.size = Pt(11)
    add_code_block(doc, "cd ~/cognitrack\ncp .env.example .env\nnano .env")
    
    p_env = doc.add_paragraph()
    p_env.paragraph_format.line_spacing = 1.15
    p_env.paragraph_format.space_after = Pt(4)
    p_env.add_run("Configure the following required keys in .env:\n")
    p_env.add_run("• GROQ_API_KEY: ").bold = True
    p_env.add_run("Valid Groq API key (gsk_...)\n")
    p_env.add_run("• OPENAI_API_KEY: ").bold = True
    p_env.add_run("Valid OpenAI key (sk_...)\n")
    p_env.add_run("• ADMIN_PASSWORD: ").bold = True
    p_env.add_run("Strong password for the admin evaluation portal\n")
    p_env.add_run("• PARTICIPANT_TOKEN_SECRET: ").bold = True
    p_env.add_run("Random 32-character hex secret (e.g., generate with: openssl rand -hex 32)")

    # Step C
    sc = doc.add_paragraph()
    sc.paragraph_format.space_before = Pt(6)
    sc.paragraph_format.space_after = Pt(2)
    rc_b = sc.add_run("Step 3: Launch Containers via Docker Compose")
    rc_b.bold = True
    rc_b.font.name = "Segoe UI"
    rc_b.font.size = Pt(11)
    add_code_block(doc, "docker compose up -d --build\n\n# Inspect live container logs\ndocker compose logs -f\n\n# Confirm healthcheck status (should show 'healthy')\ndocker compose ps")

    # 5. Critical HTTPS / Webcam Rule
    h5 = doc.add_heading("5. CRITICAL: HTTPS & SSL Requirement for Webcam Access", level=1)
    h5.paragraph_format.space_before = Pt(14)
    h5.paragraph_format.space_after = Pt(4)
    for r in h5.runs:
        r.font.name = "Segoe UI"
        r.font.size = Pt(14)
        r.font.color.rgb = RGBColor(185, 28, 28)
        r.bold = True

    add_callout(
        doc,
        "Browser Security Policy: navigator.mediaDevices.getUserMedia",
        "Modern web browsers (Google Chrome, Mozilla Firefox, Apple Safari, Microsoft Edge) strictly block "
        "webcam and microphone access on non-secure origins.\n\n"
        "Webcams ONLY initialize on:\n"
        "  1. https:// (Any SSL encrypted domain or IP)\n"
        "  2. http://localhost (Special loopback exception for local development)\n\n"
        "If users navigate to http://<VM_IP>:8002 directly over plain HTTP, the browser will refuse camera permission, "
        "causing facial and eye tracking to fail.",
        bg_hex="FFFBEB",
        border_color="D97706"
    )

    p_sol = doc.add_paragraph()
    p_sol.paragraph_format.line_spacing = 1.15
    p_sol.paragraph_format.space_after = Pt(4)
    p_sol.add_run("The deployment engineer must choose one of the following two solutions:\n").bold = True
    
    p_sola = doc.add_paragraph()
    p_sola.paragraph_format.line_spacing = 1.15
    p_sola.paragraph_format.space_after = Pt(2)
    p_sola.add_run("Solution A: Production Nginx Reverse Proxy with Free Let's Encrypt SSL\n").bold = True
    p_sola.add_run("Point a domain (e.g., assessment.yourorg.com) to the VM IP, install Nginx and Certbot, and run:")
    add_code_block(doc, "sudo apt update && sudo apt install -y nginx certbot python3-certbot-nginx\n# Configure reverse proxy upstream http://127.0.0.1:8002\nsudo certbot --nginx -d assessment.yourorg.com")

    p_solb = doc.add_paragraph()
    p_solb.paragraph_format.line_spacing = 1.15
    p_solb.paragraph_format.space_after = Pt(2)
    p_solb.add_run("Solution B: SSH Port Forwarding (For Private QA Testing Without a Domain)\n").bold = True
    p_solb.add_run("Run this command on your local client machine to tunnel VM port 8002 to your laptop:")
    add_code_block(doc, "ssh -L 8002:localhost:8002 user@<VM_PUBLIC_IP>\n# Then open http://localhost:8002 in your local browser (camera will work!)")

    # 6. Data Persistence & Backups
    h6 = doc.add_heading("6. Data Persistence & Volume Backups", level=1)
    h6.paragraph_format.space_before = Pt(14)
    h6.paragraph_format.space_after = Pt(4)
    for r in h6.runs:
        r.font.name = "Segoe UI"
        r.font.size = Pt(14)
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.bold = True

    p_data = doc.add_paragraph()
    p_data.paragraph_format.line_spacing = 1.15
    p_data.paragraph_format.space_after = Pt(6)
    p_data.add_run(
        "All participant interaction data, dynamic domains, and database tables are persisted on the host VM "
        "inside the mounted ./data directory:\n"
        "• data/cognitrack.db — Primary SQLite telemetry and session storage.\n"
        "• data/tasks_dataset.csv — Dynamic assessment questions filtered by domain and cohort.\n"
        "• data/users.csv — Registered participant and admin accounts.\n"
        "Because ./data is mapped as a persistent volume in docker-compose.yml, restarting or rebuilding containers "
        "will NEVER wipe out candidate assessment data."
    )

    doc.save(output_path)
    print(f"Successfully generated DOCX: {output_path}")

if __name__ == "__main__":
    target = Path(r"c:\Users\DELL\Downloads\Test_merged_8\Test_merged_8\Towards-Responsible-AI-Quantifying-Cognitive-Load-in-Human-AI-Collaboration-thomas\CogniTrack_AI_VM_Deployment_Handoff_Guide.docx")
    create_handoff_docx(str(target))

