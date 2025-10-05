from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required, current_user

from ..extensions import db
from ..forms import ProfileForm, SkillForm, EducationForm, ProjectForm
from ..models import User, Profile, Skill, Education, Project


bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")


@bp.route("/")
@login_required
def index():
    profile = current_user.profile
    skills = Skill.query.filter_by(user_id=current_user.id).order_by(Skill.proficiency.desc(), Skill.name).all()
    educations = Education.query.filter_by(user_id=current_user.id).order_by(Education.end_year.desc().nullslast()).all()
    projects = Project.query.filter_by(user_id=current_user.id).order_by(Project.id.desc()).all()
    return render_template(
        "dashboard/index.html",
        profile=profile,
        skills=skills,
        educations=educations,
        projects=projects,
        profile_form=ProfileForm(obj=profile),
        skill_form=SkillForm(),
        education_form=EducationForm(),
        project_form=ProjectForm(),
    )


@bp.route("/profile", methods=["POST"])
@login_required
def update_profile():
    form = ProfileForm()
    if form.validate_on_submit():
        profile: Profile = current_user.profile
        profile.headline = form.headline.data
        profile.summary = form.summary.data
        profile.location = form.location.data
        profile.website = form.website.data
        profile.github = form.github.data
        profile.linkedin = form.linkedin.data
        profile.twitter = form.twitter.data
        profile.avatar_url = form.avatar_url.data
        db.session.commit()
        flash("Profile updated", "success")
    else:
        flash("Please correct the errors in your profile form", "danger")
    return redirect(url_for("dashboard.index"))


@bp.route("/skills", methods=["POST"])
@login_required
def add_skill():
    form = SkillForm()
    if form.validate_on_submit():
        skill = Skill(user_id=current_user.id, name=form.name.data, proficiency=int(form.proficiency.data))
        db.session.add(skill)
        db.session.commit()
        flash("Skill added", "success")
    else:
        flash("Please fix errors in skill form", "danger")
    return redirect(url_for("dashboard.index"))


@bp.route("/skills/<int:skill_id>/delete", methods=["POST"])
@login_required
def delete_skill(skill_id: int):
    skill = Skill.query.filter_by(id=skill_id, user_id=current_user.id).first_or_404()
    db.session.delete(skill)
    db.session.commit()
    flash("Skill deleted", "info")
    return redirect(url_for("dashboard.index"))


@bp.route("/education", methods=["POST"])
@login_required
def add_education():
    form = EducationForm()
    if form.validate_on_submit():
        edu = Education(
            user_id=current_user.id,
            school=form.school.data,
            degree=form.degree.data,
            field=form.field.data,
            start_year=form.start_year.data,
            end_year=form.end_year.data,
            description=form.description.data,
        )
        db.session.add(edu)
        db.session.commit()
        flash("Education added", "success")
    else:
        flash("Please fix errors in education form", "danger")
    return redirect(url_for("dashboard.index"))


@bp.route("/education/<int:edu_id>/delete", methods=["POST"])
@login_required
def delete_education(edu_id: int):
    edu = Education.query.filter_by(id=edu_id, user_id=current_user.id).first_or_404()
    db.session.delete(edu)
    db.session.commit()
    flash("Education deleted", "info")
    return redirect(url_for("dashboard.index"))


@bp.route("/projects", methods=["POST"])
@login_required
def add_project():
    form = ProjectForm()
    if form.validate_on_submit():
        project = Project(
            user_id=current_user.id,
            title=form.title.data,
            description=form.description.data,
            tech_stack=form.tech_stack.data,
            project_url=form.project_url.data,
            repo_url=form.repo_url.data,
        )
        db.session.add(project)
        db.session.commit()
        flash("Project added", "success")
    else:
        flash("Please fix errors in project form", "danger")
    return redirect(url_for("dashboard.index"))


@bp.route("/projects/<int:project_id>/delete", methods=["POST"])
@login_required
def delete_project(project_id: int):
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first_or_404()
    db.session.delete(project)
    db.session.commit()
    flash("Project deleted", "info")
    return redirect(url_for("dashboard.index"))
