from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Plant, ExpertContent
from datetime import datetime
import re
import csv
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'shatla_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'images')

db.init_app(app)

@app.template_filter('paragraphs')
def paragraphs(text):
    lines = text.split('\n')
    html_lines = [f"<p>{line.strip()}</p>" for line in lines if line.strip()]
    return '\n'.join(html_lines)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            flash('تم تسجيل الدخول بنجاح!', 'success')

            if user.account_type == 'expert':
                return redirect(url_for('expert_dashboard'))
            else:
                return redirect(url_for('dashboard'))
        else:
            flash('بيانات غير صحيحة', 'error')

    return render_template('login_page.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm-password')
        account_type = request.form.get('account-type')

        if not (username and email and password and confirm_password):
            flash('جميع الحقول مطلوبة', 'error')
            return redirect(url_for('register'))

        if password != confirm_password:
            flash('كلمتا المرور غير متطابقتين', 'error')
            return redirect(url_for('register'))

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('البريد الإلكتروني مستخدم بالفعل', 'error')
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password)
        new_user = User(username=username, email=email, password=hashed_password, account_type=account_type)
        db.session.add(new_user)
        db.session.commit()

        login_user(new_user)
        flash('تم إنشاء الحساب بنجاح!', 'success')

        if account_type == 'expert':
            return redirect(url_for('expert_dashboard'))
        else:
            return redirect(url_for('home'))

    return render_template('Create_Acc.html')

@app.route('/search', methods=['GET'])
def search_by_name():
    query = request.args.get('query', '').strip()

    if not query:
        flash("يرجى إدخال اسم النبتة")
        return redirect(url_for('home'))

    plant = Plant.query.filter(Plant.name.contains(query)).first()

    if plant:
        return render_template('plant_detail.html', plant=plant)
    else:
        return "النبتة غير موجودة", 404


@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.account_type == 'user':
        return render_template('dashboard.html')
    return redirect(url_for('login'))

@app.route('/expert_dashboard', methods=['GET', 'POST'])
@login_required
def expert_dashboard():
    if current_user.account_type == 'expert':
        if request.method == 'POST':
            content = request.form['content']
            new_content = ExpertContent(expert_id=current_user.id, content=content)
            db.session.add(new_content)
            db.session.commit()
            flash('تم نشر المحتوى بنجاح!', 'success')
        return render_template('expert.html')
    return redirect(url_for('login'))

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/plant/<int:plant_id>')
def plant_detail(plant_id):
    plant = Plant.query.get_or_404(plant_id)
    return render_template('plant_detail.html', plant=plant)


@app.route('/plants/<plant_type>')
def show_plants_by_type(plant_type):
    plants = Plant.query.filter_by(type=plant_type).all()
    return render_template('plants_by_type.html', plants=plants, type=plant_type)

EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'

@app.route('/subscribe', methods=['POST'])
def subscribe():
    email = request.form['email']
    if not re.match(EMAIL_REGEX, email):
        flash('بريد إلكتروني غير صالح.')
        return redirect(url_for('home'))

    with open('subscribers.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([email])

    flash('تم الاشتراك بنجاح!')
    return redirect(url_for('home'))
from werkzeug.utils import secure_filename

# السماح فقط بامتدادات الصور
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/add_plant', methods=['POST'])
@login_required
def add_plant():
    if current_user.account_type != 'expert':
        flash("غير مصرح لك بإضافة نبات", 'error')
        return redirect(url_for('home'))

    try:
        name = request.form['name']
        plant_type = request.form['type'] or 'غير مصنف'
        description = request.form['description']
        image = request.files['image']

        print("تم استقبال البيانات:", name, plant_type, description)

        if image and allowed_file(image.filename):
            filename = secure_filename(image.filename)
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            image.save(image_path) 

            print("تم حفظ الصورة في:", image_path)

            new_plant = Plant(
                name=name,
                type=plant_type,
                description=description,
                image=filename,
                is_approved=False
            )

            db.session.add(new_plant)
            db.session.commit()
            print("تمت إضافة النبتة: {name}, {plant_type}, {description}, {filename}")
            print("تم حفظ النبتة بنجاح في قاعدة البيانات:", name)
            flash("تم إرسال النبات للمراجعة", 'success')
            return redirect(url_for('expert_dashboard'))

        else:
            flash("يجب رفع صورة بصيغة صحيحة", 'error')
            print("الصورة غير مقبولة أو مفقودة")
            return redirect(url_for('expert_dashboard'))

    except Exception as e:
        print("خطأ أثناء الحفظ:", e)
        flash("حدث خطأ أثناء حفظ النبتة", 'error')
        return redirect(url_for('expert_dashboard'))
    
@app.route('/review_plants')
@login_required
def review_plants():
    if current_user.account_type != 'expert':
        flash("غير مصرح لك بالدخول هنا", 'error')
        return redirect(url_for('home'))

    pending_plants = Plant.query.filter_by(is_approved=False).all()
    return render_template('review_plants.html', plants=pending_plants)

@app.route('/approve_plant/<int:plant_id>')
@login_required
def approve_plant(plant_id):
    if current_user.account_type != 'expert':
        flash("غير مصرح لك", 'error')
        return redirect(url_for('home'))

    plant = Plant.query.get_or_404(plant_id)
    plant.is_approved = True
    db.session.commit()
    flash("تمت الموافقة على النبتة", 'success')
    return redirect(url_for('review_plants'))


if __name__ == '__main__':
    app.run(debug=True)
    