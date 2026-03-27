from flask import Flask, render_template, request, redirect
from models import db, User
from utils import calculate_poverty_score, get_recommendations, generate_advice

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# FIX for Flask 3
with app.app_context():
    db.create_all()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        user = User(
            name=request.form['name'],
            location=request.form['location'],
            income=int(request.form['income']),
            family_size=int(request.form['family_size']),
            employment_status=request.form['employment_status']
        )

        db.session.add(user)
        db.session.commit()

        return redirect(f'/dashboard/{user.id}')

    return render_template('register.html')


@app.route('/dashboard/<int:user_id>')
def dashboard(user_id):
    user = User.query.get(user_id)

    risk = calculate_poverty_score(
        user.income,
        user.family_size,
        user.employment_status
    )

    recommendations = get_recommendations(user)
    advice = generate_advice(user, risk)

    return render_template(
        'dashboard.html',
        user=user,
        risk=risk,
        recommendations=recommendations,
        advice=advice
    )


if __name__ == '__main__':
    app.run(debug=True)