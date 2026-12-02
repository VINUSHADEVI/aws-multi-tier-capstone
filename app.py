from flask import Flask, jsonify, render_template_string
import pymysql
import os
import boto3
import json
import ssl

app = Flask(__name__)

ctx = ssl.create_default_context(
    cafile="/home/ec2-user/global-bundle.pem"
)
def get_db_credentials():
    client = boto3.client("secretsmanager", region_name="ap-south-1")

    response = client.get_secret_value(
        SecretId="arn:aws:secretsmanager:ap-south-1:443490487703:secret:capstone/database/credentials-3RgvuC"
    )

    return json.loads(response["SecretString"])
def get_db():
    credentials = get_db_credentials()

    return pymysql.connect(
        host="capstone-db.cz6aycyqcsdk.ap-south-1.rds.amazonaws.com",
        user=credentials["username"],
        password=credentials["password"],
        database="capstone_app",
        port=3306,
        ssl=ctx
    )

@app.route("/")
def home():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM students")
    total = cur.fetchone()[0]
    cur.close()
    conn.close()

    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Portal</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            * { box-sizing: border-box; }
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #eef3f8;
                color: #18344d;
            }
            header {
                background: #102b46;
                color: white;
                padding: 35px 15px;
                text-align: center;
            }
            header h1 { margin: 0 0 10px; }
            header p { color: #c5d9e8; margin: 0; }
            .container {
                width: 90%;
                max-width: 1000px;
                margin: 40px auto;
            }
            .card {
                background: #1d4563;
                color: white;
                padding: 28px;
                border-radius: 15px;
                width: 100%;
                max-width: 300px;
                margin: 0 auto 30px;
                text-align: center;
                box-shadow: 0 4px 12px #cbd5e1;
            }
            .card h2 {
                font-size: 42px;
                margin: 12px 0;
            }
            .students {
                background: white;
                padding: 30px;
                border-radius: 15px;
                text-align: center;
                box-shadow: 0 4px 12px #d5dee8;
            }
            .students h2 { color: #102b46; }
            .btn {
                display: inline-block;
                background: #168b83;
                color: white;
                padding: 12px 22px;
                border-radius: 8px;
                text-decoration: none;
                margin-top: 12px;
            }
            .btn:hover { background: #106d67; }
            footer {
                text-align: center;
                padding: 25px;
                color: #64748b;
            }
            @media (max-width: 600px) {
                .container { width: 94%; margin: 25px auto; }
                .students { padding: 20px 12px; }
                header { padding: 28px 12px; }
            }
        </style>
    </head>
    <body>
        <header>
            <h1>Student Portal</h1>
            <p>Multi-Tier Web Application | AWS Capstone Project</p>
        </header>

        <main class="container">
            <div class="card">
                <p>TOTAL STUDENTS</p>
                <h2>{{ total }}</h2>
                <p>Registered Students</p>
            </div>

            <div class="students">
                <h2>Student Directory</h2>
                <p>View student details and course information.</p>
                <a class="btn" href="/students">View All Students</a>
            </div>
        </main>

        <footer>AWS Multi-Tier Web Application</footer>
    </body>
    </html>
    """, total=total)


@app.route("/health")
def health():
    return jsonify(status="healthy")


@app.route("/students")
def students():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, name, course, email, department
        FROM students
        ORDER BY id
    """)

    data = cur.fetchall()
    cur.close()
    conn.close()

    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Directory</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            * { box-sizing: border-box; }
            body {
                margin: 0;
                padding: 25px 12px;
                font-family: Arial, sans-serif;
                background: #eef3f8;
                color: #18344d;
            }
            .container {
                max-width: 1100px;
                margin: 20px auto;
                background: white;
                padding: 28px;
                border-radius: 15px;
                box-shadow: 0 4px 12px #d5dee8;
            }
            h1 {
                color: #102b46;
                text-align: center;
            }
            p { text-align: center; color: #64748b; }
            .table-wrap { overflow-x: auto; margin-top: 25px; }
            table {
                width: 100%;
                border-collapse: collapse;
                min-width: 650px;
            }
            th, td {
                padding: 14px;
                border-bottom: 1px solid #e2e8f0;
                text-align: left;
            }
            th {
                background: #102b46;
                color: white;
            }
            tr:nth-child(even) { background: #f1f6fa; }
            .btn {
                display: inline-block;
                background: #168b83;
                color: white;
                padding: 12px 22px;
                border-radius: 8px;
                text-decoration: none;
                margin-top: 25px;
            }
            .back { text-align: center; }
            @media (max-width: 600px) {
                .container { padding: 20px 12px; }
                body { padding: 10px; }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Student Directory</h1>
            <p>Registered student details and course information</p>

            <div class="table-wrap">
                <table>
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Student Name</th>
                            <th>Course</th>
                            <th>Email</th>
                            <th>Department</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for student in data %}
                        <tr>
                            {% for value in student %}
                            <td>{{ value }}</td>
                            {% endfor %}
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>

            <div class="back">
                <a class="btn" href="/">Back to Home</a>
            </div>
        </div>
    </body>
    </html>
    """, data=data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
    
[ec2-user@ip-10-0-11-94 ~]$
