from __future__ import annotations

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, IntegerField, URLField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange, Optional, Regexp, URL


class RegisterForm(FlaskForm):
    full_name = StringField("Full Name", validators=[DataRequired(), Length(min=2, max=120)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=255)])
    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=50),
            Regexp(r"^[a-zA-Z0-9_-]+$", message="Use letters, numbers, hyphens or underscores only."),
        ],
    )
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField("Confirm Password", validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Create account")


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=255)])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Log in")


class ProfileForm(FlaskForm):
    headline = StringField("Headline", validators=[Optional(), Length(max=160)])
    summary = TextAreaField("Summary", validators=[Optional(), Length(max=5000)])
    location = StringField("Location", validators=[Optional(), Length(max=120)])
    website = URLField("Website", validators=[Optional(), URL()])
    github = URLField("GitHub", validators=[Optional(), URL()])
    linkedin = URLField("LinkedIn", validators=[Optional(), URL()])
    twitter = URLField("Twitter", validators=[Optional(), URL()])
    avatar_url = URLField("Avatar URL", validators=[Optional(), URL()])
    submit = SubmitField("Save profile")


class SkillForm(FlaskForm):
    name = StringField("Skill", validators=[DataRequired(), Length(max=120)])
    proficiency = SelectField(
        "Proficiency",
        choices=[("1", "Beginner"), ("2", "Novice"), ("3", "Intermediate"), ("4", "Advanced"), ("5", "Expert")],
        validators=[DataRequired()],
        default="3",
    )
    submit = SubmitField("Add skill")


class EducationForm(FlaskForm):
    school = StringField("School", validators=[DataRequired(), Length(max=200)])
    degree = StringField("Degree", validators=[Optional(), Length(max=120)])
    field = StringField("Field of Study", validators=[Optional(), Length(max=120)])
    start_year = IntegerField("Start year", validators=[Optional(), NumberRange(min=1900, max=2100)])
    end_year = IntegerField("End year", validators=[Optional(), NumberRange(min=1900, max=2100)])
    description = TextAreaField("Description", validators=[Optional(), Length(max=2000)])
    submit = SubmitField("Add education")


class ProjectForm(FlaskForm):
    title = StringField("Project Title", validators=[DataRequired(), Length(max=200)])
    description = TextAreaField("Description", validators=[Optional(), Length(max=5000)])
    tech_stack = StringField("Tech Stack (comma separated)", validators=[Optional(), Length(max=255)])
    project_url = URLField("Project URL", validators=[Optional(), URL()])
    repo_url = URLField("Repository URL", validators=[Optional(), URL()])
    submit = SubmitField("Add project")
