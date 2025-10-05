from __future__ import annotations

from flask import Blueprint, render_template, abort

from ..models import User, Profile, Skill, Education, Project


bp = Blueprint("public", __name__)


@bp.route("/")
def home():
    return render_template("home.html")


@bp.route("/@<username>")
def portfolio(username: str):
    user = User.query.filter_by(username=username.lower()).first()
    if not user:
        abort(404)

    profile = user.profile
    skills = Skill.query.filter_by(user_id=user.id).order_by(Skill.proficiency.desc(), Skill.name).all()
    educations = Education.query.filter_by(user_id=user.id).order_by(Education.end_year.desc().nullslast()).all()
    projects = Project.query.filter_by(user_id=user.id).order_by(Project.id.desc()).all()

    return render_template(
        "public/portfolio.html",
        user=user,
        profile=profile,
        skills=skills,
        educations=educations,
        projects=projects,
    )
