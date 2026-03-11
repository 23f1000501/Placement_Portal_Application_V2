from celery import shared_task
from models.model import db, mail
from models.model import Application, Student, Company
from flask_mail import Message
import csv
import io
from datetime import datetime

@shared_task(name="tasks.send_interview_reminders")
def send_interview_reminders():
    today = datetime.now().date()
    apps = Application.query.filter(Application.interview_schedule != None).all()
    for app in apps:
        if app.interview_schedule.date() == today:
            msg = Message("Interview Today!", sender="admin@gmail.com", recipients=[app.student.user.email])
            msg.body = f"Hi {app.student.name}, your interview for {app.job_position.title} is today!"
            mail.send(msg)
    return "Reminders Processed"

@shared_task
def export_applications_csv(user_id):
    student = Student.query.filter_by(user_id=user_id).first()
    apps = Application.query.filter_by(student_id=student.id).all()
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Job', 'Company', 'Status'])
    for a in apps:
        writer.writerow([a.job_position.title, a.job_position.company.company_name, a.status])
    
    msg = Message("Your CSV Export", sender="admin@gmail.com", recipients=[student.user.email])
    msg.attach("history.csv", "text/csv", output.getvalue())
    mail.send(msg)
    return "Export Sent"

@shared_task
def monthly_placement_report():
    companies = Company.query.all()
    for comp in companies:
        msg = Message("Monthly Stats", sender="admin@gmail.com", recipients=[comp.user.email])
        msg.body = f"Hello {comp.company_name}, your placement report is ready."
        mail.send(msg)
    return "Reports Sent"
