from flask import Flask, render_template, send_file
import qrcode
import io

app = Flask(__name__)

PAGE_URL = "https://eng-mustafa.pythonanywhere.com"

ENGINEER = {
    "name_ar": "م. مصطفى فلاح",
    "name_en": "Eng. Mustafa Falah",
    "coauthor": "عبدالرحمن",
    "title": "هندسة الموارد المائية",
    "university": "الجامعة — قسم الهندسة المدنية",
    "year": "المرحلة النهائية — 2025",
}

@app.route("/")
def landing():
    return render_template("landing.html", eng=ENGINEER)

@app.route("/project")
def project():
    return render_template("project.html", eng=ENGINEER)

@app.route("/qr-view")
def qr_view():
    return render_template("qr_page.html", page_url=PAGE_URL, eng=ENGINEER)

@app.route("/qr")
def qr_download():
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=12, border=3)
    qr.add_data(PAGE_URL)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#0a3d6b", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png", download_name="qr_eng_mustafa.png", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
