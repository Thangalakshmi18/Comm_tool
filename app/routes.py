from flask import render_template, redirect, url_for, request, flash
from app import app, db
from app.models import User, Lesson, QuizQuestion, UserProgress
from app.forms import LoginForm, SignupForm
from flask_login import login_user, logout_user, login_required, current_user

@app.route('/')
def home():
    return redirect(url_for('login'))


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    form = SignupForm()
    if form.validate_on_submit():
        existing_user = User.query.filter_by(username=form.username.data).first()
        if existing_user:
            flash('User already exists. Try logging in.', 'danger')
            return redirect(url_for('login'))
        new_user = User(username=form.username.data, password=form.password.data)
        db.session.add(new_user)
        db.session.commit()
        flash('You have successfully signed up!', 'success')
        return redirect(url_for('login'))
    return render_template('signup.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.password == form.password.data:
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page or url_for('dashboard'))
        flash('Invalid credentials. Please try again.', 'danger')
    return render_template('login.html', form=form)


@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


@app.route('/pronunciation', methods=['GET', 'POST'])
@login_required
def pronunciation():
    return render_template('pronunciation.html')

@app.route('/conversation', methods=['GET', 'POST'])
@login_required
def conversation():
    return render_template('conversation.html')

@app.route('/feedback', methods=['GET', 'POST'])
@login_required
def feedback():
    return render_template('feedback.html')

# routes.py
@app.route('/grammar')
@login_required
def grammar_dashboard():
    lessons = Lesson.query.all()
    progress = UserProgress.query.filter_by(user_id=current_user.id).first()
    completed = progress.completed_lessons if progress else []

    return render_template('grammar_dashboard.html', lessons=lessons, completed=completed)

@app.route('/lesson/<int:lesson_id>')
@login_required
def lesson_view(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    return render_template('lesson_view.html', lesson=lesson)




@app.route('/quiz/<int:lesson_id>', methods=['GET', 'POST'])
@login_required
def quiz_view(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    questions = QuizQuestion.query.filter_by(lesson_id=lesson.id).all()
    progress = UserProgress.query.filter_by(user_id=current_user.id).first()

    if request.method == 'POST':
        score = 0
        feedback = []
        for q in questions:
            user_answer = request.form.get(f'question_{q.id}')
            correct = user_answer == q.correct_answer
            feedback.append(correct)
            if correct:
                score += 1

        if lesson.id not in progress.completed_lessons:
            progress.completed_lessons.append(lesson.id)
            progress.current_lesson_id = lesson.id + 1
            db.session.commit()

        return render_template('quiz_result.html', score=score, total=len(questions), feedback=feedback)

    return render_template('quiz_view.html', lesson=lesson, questions=questions)

@app.route('/admin/lessons', methods=['GET', 'POST'])
@login_required
def admin_lessons():
    if current_user.username != 'admin':
        abort(403)

    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        new_lesson = Lesson(title=title, content=content)
        db.session.add(new_lesson)
        db.session.commit()
        flash('Lesson added!', 'success')
        return redirect(url_for('admin_lessons'))

    lessons = Lesson.query.all()
    return render_template('admin_lessons.html', lessons=lessons)


@app.route('/review')
@login_required
def review_lessons():
    progress = UserProgress.query.filter_by(user_id=current_user.id).first()
    completed = Lesson.query.filter(Lesson.id.in_(progress.completed_lessons)).all()
    return render_template('review.html', lessons=completed)
