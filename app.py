from flask import Flask, render_template, send_file, request, redirect, session
import sqlite3
import io

from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    HRFlowable, ListFlowable, ListItem
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4

app = Flask(__name__)
app.secret_key = "secret123"


# ---------------- DATABASE ----------------
def get_db():
    conn = sqlite3.connect("user.db")
    
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""INSERT or IGNORE INTO users (username, password)VALUES (?, ?)""", ("nithin", "1234"))
    conn.commit()
    conn.close()


# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/index")
        else:
            error = "Invalid Username or Password"

    return render_template("login.html", error=error)


# ---------------- HOME ----------------
@app.route("/index")
def home():
    if "user" not in session:
        return redirect("/")
    return render_template("index.html", user=session["user"])


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


# ---------------- PDF DOWNLOAD ----------------
@app.route("/download-pdf")
def download_pdf():
    if "user" not in session:
        return redirect("/")

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    content = []

    name_style = ParagraphStyle(
        "NameStyle",
        fontName="Helvetica-Bold",
        alignment=1
    )

    section_style = ParagraphStyle(
        "SectionStyle",
        parent=styles["Heading2"],
        spaceBefore=0,
        spaceAfter=0
    )

    normal = styles["Normal"]

    # -------- HEADER --------
    content.append(Paragraph("NITHIN KUMAR", name_style))
    content.append(Paragraph(
      "📍 Ichapuram, Srikakulam, AP, India | 📧 nithinkumarnk04@gmail.com | 📞 +91-7680034566",
        ParagraphStyle("center", parent=normal, alignment=1)
    ))
    content.append(Spacer(1, 8))

    # -------- OBJECTIVE --------
    content.append(Paragraph("Objective", section_style))
    content.append(HRFlowable(width="100%", thickness=2))
    content.append(Paragraph(
        "Looking to start my career in a company that offers learning opportunities and professional growth.",
        normal
    ))
    content.append(Spacer(1, 8))
    
    # ---------- EDUCATION ---------- 
    content.append(Paragraph("Education", section_style)) 
    content.append(HRFlowable(width="100%", thickness=2, spaceBefore=2, spaceAfter=4)) 
    content.append(Paragraph("• <b>B.Tech</b><br/>Miracle Educational Society Group of Institutions<br/>CGPA: 6.5 | Passed Out: 2025", normal)) 
    content.append(Spacer(1, 6)) 
    content.append(Paragraph("• <b>Intermediate</b><br/>Harbor Junior College<br/>Percentage: 49.1% | Passed Out: 2020", normal)) 
    content.append(Spacer(1, 6)) 
    content.append(Paragraph("• <b>SSC</b><br/>Swarna Bharathi English Medium School<br/>Percentage: 75% | Passed Out: 2019", normal)) 
    content.append(Spacer(1, 4)) 
    content.append(Spacer(1, 4))
    # ---------- INTERNSHIPS ---------- 
    content.append(Paragraph("Internships", section_style)) 
    content.append(HRFlowable(width="100%", thickness=2, spaceBefore=2, spaceAfter=4)) 
    content.append(Paragraph(" • <b>SkillUp</b><br/>I've successfully completed Python for Beginners. In SkillUp by #Simplilearn", normal)) 
    content.append(Spacer(1, 6)) 
    content.append(Paragraph(" • <b>EXCELR</b><br/>I've succesfully completed a 6 week short-term internship on **Python FullStack**", normal))
    content.append(Spacer(1, 4)) 
    content.append(Spacer(1, 4)) 
    # ---------- SKILLS ---------- 
    content.append(Paragraph("Technical Skills", section_style)) 
    content.append(HRFlowable(width="100%", thickness=2, spaceBefore=2, spaceAfter=4)) 
    content.append(Paragraph(" • <b>Programming:</b> HTML, CSS, Python", normal)) 
    content.append(Paragraph(" • <b>Frameworks & Libraries:</b> Bootstrap, Pandas, NumPy, Flask", normal)) 
    content.append(Spacer(1, 4)) 
    content.append(Spacer(1, 4)) 
    # ---------- PROJECTS ---------- 
    content.append(Paragraph("Projects", section_style)) 
    content.append(HRFlowable(width="100%", thickness=2, spaceBefore=2, spaceAfter=4)) 
    content.append(Paragraph( " • <b>Tasty Snacks Website</b><br/>" "Developed a responsive snack ordering website using HTML, CSS, Bootstrap, and JavaScript. The project includes snack listings, add-to-cart functionality, filtering options, and a simple user-friendly design." "Uses: HTML, CSS, Bootstrap, JavaScript." "Used For: Ordering snacks online, viewing snack details, adding items to cart, and filtering snacks based on categories for a better user experience.", normal )) 
    content.append(Spacer(1, 8)) 
    content.append(Paragraph( " • <b>Hapoflix Website</b><br/>" "Developed a responsive video streaming website using HTML, CSS, Bootstrap, and JavaScript featuring carousel banners, dropdown navigation, FAQ toggle, and interactive UI components, used for streaming high-quality videos, providing a user-friendly interface, and supporting multiple video formats across devices.</p>" "</li>.", normal )) 
    content.append(Spacer(1, 4)) 
    content.append(Spacer(1, 4)) 
    # ---------- EXTRA ---------- 
    content.append(Paragraph("Hobbies", section_style)) 
    content.append(HRFlowable(width="100%", thickness=2, spaceBefore=2, spaceAfter=4)) 
    certs= ListFlowable([ ListItem(Paragraph("Listening Music",normal)), 
                         ListItem(Paragraph("Playing games", normal)) ], bulletType="bullet", start=None, leftIndent=15 ) 
    content.append(certs) 
    content.append(Spacer(1, 4)) 
    content.append(Spacer(1, 4))

    # -------- SKILLS ------
    content.append(Paragraph("Strengths", section_style))
    content.append(HRFlowable(width="100%", thickness=2))

    strengths = ListFlowable(
        [
            ListItem(Paragraph("Honest and Hardworking", normal)),
            ListItem(Paragraph("Good learning attitude", normal)),
        ],
        bulletType="bullet",
        start=None,
        leftIndent=15
    )
    content.append(strengths)
    content.append(Spacer(1, 8))

    # -------- CERTIFICATIONS --------
    content.append(Paragraph("Certifications", section_style))
    content.append(HRFlowable(width="100%", thickness=2))

    certs = ListFlowable(
        [
            ListItem(Paragraph("Python for Beginners – SkillUp", normal)),
            ListItem(Paragraph("Python Full Stack – EXCELR", normal)),
        ],
        bulletType="bullet",
        start=None,
        leftIndent=15
    )
    content.append(certs)
    content.append(Spacer(1, 4)) 
    content.append(Spacer(1, 4))

    content.append(Paragraph("Declaration", section_style)) 
    content.append(HRFlowable(width="100%", thickness=2, spaceBefore=2,spaceAfter=4)) 
    content.append(Paragraph( "I hereby declare   that the information provided above is true to the best of my knowledge" " and belief.", normal ))

    # -------- BUILD PDF --------
    doc.build(content)
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="Nithin_Kumar_Resume.pdf",
        mimetype="application/pdf"
    )


# ---------------- RUN ----------------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
