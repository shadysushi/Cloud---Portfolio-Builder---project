from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_user, logout_user, login_required, current_user

from ..extensions import db
from ..forms import RegisterForm, LoginForm
from ..models import User, Profile


bp = Blueprint("auth", __name__, url_prefix="/auth")


@bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))

    form = RegisterForm()
    if form.validate_on_submit():
        exists = User.query.filter((User.email == form.email.data) | (User.username == form.username.data)).first()
        if exists:
            flash("Email or username already in use", "danger")
            return render_template("auth/register.html", form=form)

        user = User(email=form.email.data.lower(), username=form.username.data.lower(), full_name=form.full_name.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.flush()
        # Create an empty profile row
        profile = Profile(user_id=user.id)
        db.session.add(profile)
        db.session.commit()

        login_user(user)
        flash("Welcome! Let's set up your portfolio.", "success")
        return redirect(url_for("dashboard.index"))

    return render_template("auth/register.html", form=form)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter(User.email == form.email.data.lower()).first()
        if not user or not user.check_password(form.password.data):
            flash("Invalid credentials", "danger")
            return render_template("auth/login.html", form=form)
        login_user(user)
        flash("Logged in successfully", "success")
        next_url = request.args.get("next")
        return redirect(next_url or url_for("dashboard.index"))

    return render_template("auth/login.html", form=form)


@bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out", "info")
    return redirect(url_for("public.home"))
