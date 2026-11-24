import os
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

def create_handoff_pdf(output_path):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=40,
        rightMargin=40,
        topMargin=40,
        bottomMargin=40
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#0F172A'),
        alignment=1, # Center
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'DocSub',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#64748B'),
        alignment=1, # Center
        spaceAfter=14
    )
    
    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )
    
    h1_alert_style = ParagraphStyle(
        'Heading1_Alert',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#B91C1C'),
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#334155'),
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#334155'),
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=3
    )
    
    callout_title_style = ParagraphStyle(
        'CalloutTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor('#065F46')
    )
    
    callout_text_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#047857')
    )

    warn_title_style = ParagraphStyle(
        'WarnTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor('#9A3412')
    )
    
    warn_text_style = ParagraphStyle(
        'WarnText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#B45309')
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#0F172A')
    )

    table_hdr_style = ParagraphStyle(
        'TableHdr',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=11,
        textColor=colors.white
    )

    table_body_style = ParagraphStyle(
        'TableBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#334155')
    )

    story = []

    # Title & Subtitle
    story.append(Paragraph("CogniTrack AI — VM Deployment & Handoff Guide", title_style))
    story.append(Paragraph("Standard Operating Procedure for Production Deployment on Linux Virtual Machines", subtitle_style))

    # Notice Box: DEPLOYMENT_HANDOFF.md in Codebase
    notice_content = [
        [Paragraph("<b>DOCUMENTATION NOTICE: IN-REPOSITORY REFERENCE</b>", callout_title_style)],
        [Paragraph(
            "A full Markdown version of this guide is maintained directly in the root of the repository as: "
            "<b>DEPLOYMENT_HANDOFF.md</b> along with <b>Dockerfile</b>, <b>docker-compose.yml</b>, "
            "<b>.dockerignore</b>, and <b>.env.example</b>. "
            "The recipient engineer can view it directly on the server via terminal (<code>cat DEPLOYMENT_HANDOFF.md</code>) "
            "or their code editor.",
            callout_text_style
        )]
    ]
    notice_table = Table(notice_content, colWidths=[530])
    notice_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#ECFDF5')),
        ('BOX', (0,0), (-1,-1), 1.5, colors.HexColor('#10B981')),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(notice_table)
    story.append(Spacer(1, 10))

    # 1. Overview & System Architecture
    story.append(Paragraph("1. Overview & System Architecture", h1_style))
    story.append(Paragraph(
        "CogniTrack AI is an AI-interaction assessment and cognitive load analytics platform. "
        "The system architecture is engineered for single-port deployment on modern Linux servers:",
        body_style
    ))
    story.append(Paragraph("• <b>Unified Server:</b> FastAPI (Python 3.10) serves both API endpoints and the frontend SPA UI on port <b>8002</b>. No independent Node.js process is required in production.", bullet_style))
    story.append(Paragraph("• <b>Telemetry Engine:</b> Tracks real-time eye aspect ratio (EAR), gaze PERCLOS, facial action units, keystroke pauses, and mouse kinematics via OpenCV, MediaPipe, and Tesseract.", bullet_style))
    story.append(Paragraph("• <b>Inference Models:</b> Pre-trained XGBoost and LightGBM models predict Cognitive Load Index (CLI) levels (Low, Moderate, High, Overload).", bullet_style))
    story.append(Paragraph("• <b>Persistence:</b> Local SQLite database (<code>data/cognitrack.db</code>) and CSV dynamic registries persist in the <code>./data/</code> volume mount.", bullet_style))
    story.append(Spacer(1, 8))

    # 2. Package Checklist
    story.append(Paragraph("2. Project Handoff Package Checklist", h1_style))
    story.append(Paragraph(
        "When handing off this project to the engineer (via ZIP file or Git repository), "
        "ensure machine-specific and secret files are excluded:",
        body_style
    ))

    checklist_data = [
        [Paragraph("Item / Directory", table_hdr_style), Paragraph("Status", table_hdr_style), Paragraph("Description & Reason", table_hdr_style)],
        [Paragraph("backend/ & frontend/", table_body_style), Paragraph("<font color='#15803d'><b>INCLUDE ✓</b></font>", table_body_style), Paragraph("FastAPI server code and static UI frontend assets.", table_body_style)],
        [Paragraph("data/ & models/", table_body_style), Paragraph("<font color='#15803d'><b>INCLUDE ✓</b></font>", table_body_style), Paragraph("Task datasets (tasks_dataset.csv), users, and ML weights.", table_body_style)],
        [Paragraph("Dockerfile & docker-compose.yml", table_body_style), Paragraph("<font color='#15803d'><b>INCLUDE ✓</b></font>", table_body_style), Paragraph("Container definitions with pre-configured Linux graphics libs.", table_body_style)],
        [Paragraph(".env.example & DEPLOYMENT_HANDOFF.md", table_body_style), Paragraph("<font color='#15803d'><b>INCLUDE ✓</b></font>", table_body_style), Paragraph("Environment configuration template and terminal manual.", table_body_style)],
        [Paragraph("venv/ or .venv/", table_body_style), Paragraph("<font color='#b91c1c'><b>EXCLUDE ✗</b></font>", table_body_style), Paragraph("Local Windows virtualenv. Will not execute on Linux.", table_body_style)],
        [Paragraph("node_modules/", table_body_style), Paragraph("<font color='#b91c1c'><b>EXCLUDE ✗</b></font>", table_body_style), Paragraph("Heavy build artifacts; FastAPI serves compiled assets directly.", table_body_style)],
        [Paragraph(".env (with real API keys)", table_body_style), Paragraph("<font color='#b91c1c'><b>EXCLUDE ✗</b></font>", table_body_style), Paragraph("Never transmit live secrets in plain archives. Recipient sets .env.", table_body_style)],
    ]
    check_table = Table(checklist_data, colWidths=[140, 80, 310])
    check_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E293B')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(check_table)
    story.append(Spacer(1, 8))

    # 3. Why Docker
    story.append(Paragraph("3. Containerization Rationale (Why Docker is Recommended)", h1_style))
    story.append(Paragraph(
        "OpenCV and MediaPipe require low-level C-shared libraries (<code>libgl1</code>, <code>libgles2</code>, <code>libglib2.0-0</code>, <code>libgomp1</code>). "
        "Installing these manually on disparate Linux VMs often leads to broken dependencies. "
        "Docker packages these libraries into an isolated Debian container, ensuring the app runs in 1 command without OS version issues.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # 4. Deployment Steps
    story.append(Paragraph("4. Step-by-Step VM Deployment Execution", h1_style))
    
    def make_code_box(code_str):
        p_code = Paragraph(code_str.replace('\n', '<br/>'), code_style)
        tbl = Table([[p_code]], colWidths=[530])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F1F5F9')),
            ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        return tbl

    story.append(Paragraph("<b>Step 1: Install Docker on the VM (Ubuntu 22.04 or 24.04 LTS)</b>", body_style))
    story.append(make_code_box("curl -fsSL https://get.docker.com -o get-docker.sh<br/>sudo sh get-docker.sh && sudo usermod -aG docker $USER && newgrp docker"))
    story.append(Spacer(1, 5))

    story.append(Paragraph("<b>Step 2: Unzip Project and Set Environment Keys</b>", body_style))
    story.append(make_code_box("cd ~/cognitrack<br/>cp .env.example .env && nano .env<br/># Configure: GROQ_API_KEY, OPENAI_API_KEY, ADMIN_PASSWORD, PARTICIPANT_TOKEN_SECRET"))
    story.append(Spacer(1, 5))

    story.append(Paragraph("<b>Step 3: Launch Containers with Docker Compose</b>", body_style))
    story.append(make_code_box("docker compose up -d --build<br/>docker compose ps        # Verify status is healthy<br/>docker compose logs -f   # View live real-time logs"))
    story.append(Spacer(1, 8))

    # 5. Critical Camera Rule
    story.append(Paragraph("5. CRITICAL: HTTPS / SSL Requirement for Webcam Telemetry", h1_alert_style))
    
    warn_content = [
        [Paragraph("<b>BROWSER SECURITY CONSTRAINT: WEBCAM ACCESS REQUIRES HTTPS</b>", warn_title_style)],
        [Paragraph(
            "Modern web browsers (Chrome, Edge, Firefox, Safari) strictly block <b>navigator.mediaDevices.getUserMedia</b> "
            "over unencrypted HTTP when accessed via an IP address (e.g. <code>http://34.120.x.x:8002</code>). "
            "Webcams will ONLY initialize on <b>https://</b> or <b>http://localhost</b>.<br/>"
            "If deployed over plain HTTP, camera tracking will fail because the browser will refuse camera permission.",
            warn_text_style
        )]
    ]
    warn_table = Table(warn_content, colWidths=[530])
    warn_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFFBEB')),
        ('BOX', (0,0), (-1,-1), 1.5, colors.HexColor('#F59E0B')),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(warn_table)
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>Solution A (Production): Nginx Reverse Proxy + Free Certbot SSL</b>", body_style))
    story.append(make_code_box("sudo apt install -y nginx certbot python3-certbot-nginx<br/># Point your domain (e.g. assessment.yourdomain.com) to VM IP<br/>sudo certbot --nginx -d assessment.yourdomain.com"))
    story.append(Spacer(1, 5))

    story.append(Paragraph("<b>Solution B (Private QA Testing): SSH Port Forwarding</b>", body_style))
    story.append(make_code_box("# Run on local client computer to tunnel VM port 8002 to localhost:<br/>ssh -L 8002:localhost:8002 user@&lt;VM_PUBLIC_IP&gt;<br/># Then open http://localhost:8002 in browser (webcam works over localhost!)"))
    story.append(Spacer(1, 8))

    # 6. Data Persistence
    story.append(Paragraph("6. Data Persistence & SQLite Storage", h1_style))
    story.append(Paragraph(
        "All participant data, task configs, and interaction metrics persist in the <code>./data/</code> volume mount: "
        "<code>data/cognitrack.db</code> (SQLite database), <code>data/tasks_dataset.csv</code> (assessment questions), and "
        "<code>data/users.csv</code> (participant accounts). "
        "Stopping or upgrading containers will not erase collected data.",
        body_style
    ))

    doc.build(story)
    print(f"Successfully generated PDF: {output_path}")

if __name__ == "__main__":
    target = Path(r"c:\Users\DELL\Downloads\Test_merged_8\Test_merged_8\Towards-Responsible-AI-Quantifying-Cognitive-Load-in-Human-AI-Collaboration-thomas\CogniTrack_AI_VM_Deployment_Handoff_Guide.pdf")
    create_handoff_pdf(str(target))

