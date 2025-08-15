from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.forms import LoginForm, RegistrationForm
from app.models.user import User
from app.services import auth_service

web = Blueprint('web', __name__)

@web.route('/')
def index():
    return render_template('index.html')

@web.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('web.index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = auth_service.login_user(form.email.data, form.password.data)
        if user:
            login_user(user)
            flash('Logged in successfully.', 'success')
            return redirect(url_for('web.index'))
        else:
            flash('Invalid email or password.', 'danger')
    return render_template('auth/login.html', form=form)

@web.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('web.login'))

from app.schemas.auth import UserRegisterSchema

@web.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('web.index'))
    form = RegistrationForm()
    if form.validate_on_submit():
        user_data = UserRegisterSchema(
            email=form.email.data,
            password=form.password.data,
            full_name=form.full_name.data,
            company_name=form.company_name.data
        )
        user, message = auth_service.register_user(user_data)
        if user:
            flash(message, 'success')
            login_user(user)
            return redirect(url_for('web.index'))
        else:
            flash(message, 'danger')
    return render_template('auth/register.html', form=form)
