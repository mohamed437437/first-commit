# from flask import Flask, render_template, request
# from wtforms.validators import DataRequired, Length, length
# app=Flask(__name__)

# @app.route('/')
# def home():
#     return render_template('home.html')

# @app.route("/jobs")
# def jobs():
#     return render_template("jobs.html")

# @app.route("/create")
# def create():
#     return render_template("create.html")
    
# @app.route('/<name>')
# def welcome(name):
#     return f'welcome {name} to my website'    

# @app.route('/users' ,methods=['GET','POST'])
# def users():
#     users={'dina': 'dina@gmail.com' ,'ahmed':'ahmed@gmail.com'}
#     if request.method=='GET':
#         return f'users ake{users}'
#     elif request.method=='POST':
#         return 'the request is post' 
 
# @app.route('/hello')
# def hello():
#     name='Dina Dashid'
#     email='dina@gmail.com'
#     return render_template('hello.html',n=name, e=email)

# from flask_wtf import FlaskForm
# from wtforms import StringField ,PasswordField ,SubmitField
# from wtforms.validators import DataRequired,Length ,Email, EqualTo
# app.config['SECRET_KEY'] = 'mysecretkey123'
# class RegistrationForm(FlaskForm):
#     username = StringField('Username', validators=[DataRequired(), Length(min=2, max=20)])
#     email = StringField('Email', validators=[DataRequired(), Email()])
#     password = PasswordField('Password', validators=[DataRequired()])
#     confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
#     submit = SubmitField('Sign Up')
# @app.route('/register',methods=['GET','POST'])
# def reg():
#     form=RegistrationForm()
#     return render_template('register.html',form=form)   

from turtle import tilt, title
from flask import Flask, jsonify, redirect, render_template, request, url_for
from flask_sqlalchemy  import SQLAlchemy 
from flask_migrate import Migrate, migrate
app=Flask(__name__)
app.config['SECRET_KEY']='myseretky'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'  # ملف site.db هيبقى في نفس المجلد
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db=SQLAlchemy(app)
migrate=Migrate(app,db)
class Job(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(50),nullable=False)
    company=db.Column(db.String(50),nullable=False)
    location=db.Column(db.String(50),nullable=False)

@app.route('/')
def home():
    return render_template('base.html')
@app.route('/jobs')
def jobs():
    jobs=Job.query.all()
    return render_template('jobs.html',jobs=jobs)        

@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        print("Form Data:", request.form)  # 👈 هيطبعلك الداتا في الكونسول

        title = request.form.get("title")
        company = request.form.get("company")
        location = request.form.get("location")

        if not title or not company or not location:
            return "Missing data", 400

        job = Job(title=title, company=company, location=location)
        db.session.add(job)
        db.session.commit()
        return redirect(url_for("jobs"))

    return render_template("create.html")


@app.route('/api/jobs' ,methods=['GET'])
def get_jobs():
    jobs=Job.query.all()
    data=[]
    for job in jobs:
        _job={}
        _job['id']=job.id
        _job['title']=job.title
        _job['company']=job.company
        _job['location']=job.location
        data.append(_job)
    return {'jobs':data}    

@app.route('/api/jobs/<id>' ,methods=['GET'])
def get_job(id):
    job=Job.query.get_or_404(id)
    data={'id':job.id,'title':job.title,'company':job.company,'location':job.location} 
    return jsonify(data)   


@app.route('/api/jobs', methods=['POST'])
def create_job():
    data = request.get_json()
    new_job = Job(
        title=data['title'],
        company=data['company'],
        location=data['location']
    )
    db.session.add(new_job)
    db.session.commit()
    return jsonify({'message': 'Job created successfully!'}), 201



@app.route('/api/jobs/update/<id>', methods=['PUT'])
def update_job(id):
    job = Job.query.get_or_404(id)
    if request.method == 'PUT':
        data = request.get_json()
        job.title = data['title']
        job.company = data['company']
        job.location = data['location']
        db.session.commit()
        return 'job updated successfully'




@app.route('/api/jobs/delete/<id>', methods=['DELETE'])
def delete_job(id):
    job = Job.query.get_or_404(id)
    db.session.delete(job)
    db.session.commit()
    return jsonify({'message': 'Job deleted successfully!'})    