from flask import Flask, render_template ,request , redirect,url_for
from flask_sqlalchemy import SQLAlchemy
import datetime
import io
import base64
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:Partha%23123@localhost/data_analysis'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=['GET', 'POST'])
def upload():
    if request.method == "POST":
        file = request.files["file"]

        if not file:
            return "No file Uploaded.", 400
        
        try:
            df = pd.read_csv(file)
        except Exception as e:
            return f"Could not read CSV: {e}", 400
        
        if df.shape[1] < 1:
            return "CSV must have at least one column.", 400

        # Extract useful info
        columns = df.columns.tolist()
        preview_table = df.head(10).to_html(classes="table table-bordered table-striped")
        rows_count = len(df)

        # Pass extracted info to template
        return render_template(
            "upload.html",
            columns=columns,
            preview_table=preview_table,
            rows_count=rows_count
        )

    return render_template("upload.html")


    

    return render_template("upload.html")

@app.route("/aboutus",methods = ['GET','POST'])
def aboutus():
    return render_template("aboutus.html")


class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.Text, nullable=False)
    submitted_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)

@app.route("/feed",methods = ['GET','POST'])
def feed():
    if request.method == "POST":
        message = request.form["message"]

        new_feedback = Feedback(message=message)
        db.session.add(new_feedback)
        db.session.commit()

        return redirect(url_for("index"))
    
    return render_template("feed.html")

@app.route("/view_feedback")
def view_feedback():
    feedbacks = Feedback.query.order_by(Feedback.submitted_at.desc()).all()
    return render_template("view_feedback.html", feedbacks=feedbacks)




if __name__ == "__main__":
    with app.app_context():
        db.create_all()  
    app.run(debug=True,port=5001)
