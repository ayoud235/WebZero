from flask import Flask, request, jsonify, render_template
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

# الصفحة الرئيسية
@app.route("/")
def index():
    return render_template("index.html")

# استقبال الطلب من الفورم
@app.route("/send", methods=["POST"])
def send_request():
    data = request.json

    # استلام البيانات من الفورم
    first_name = data.get("first_name")
    last_name = data.get("last_name")
    email_use = data.get("email_use")  # تم التغيير هنا
    country = data.get("country")
    

    # إنشاء الرسالة
    email = EmailMessage()
    email["From"] = "webzero501@gmail.com"  # ضع هنا إيميلك
    email["To"] = "webzero501@gmail.com"    # نفس الإيميل أو أي إيميل تريد أن تصل إليه الرسائل
    email["Subject"] = "New WebZero Request"
    email.set_content(f"""
New request received:

Name: {first_name} {last_name}
Email: {email_use}
Country: {country}

""")

    # إرسال البريد عبر Gmail SMTP
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login("webzero501@gmail.com", "kpot edpa gxzz iyzc")  # ضع App Password هنا
            smtp.send_message(email)
        return jsonify({"message": "Request sent successfully"})
    except Exception as e:
        return jsonify({"message": "Cannot send request. Check your server.", "error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
