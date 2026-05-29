from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import urlparse

from app.core.profile_photo import profile_photo_path
from app.core.supabase_client import SupabaseError, eq, rest_insert, rest_select, rest_update


@dataclass(frozen=True)
class CompletionItem:
    key: str
    label: str
    complete: bool
    detail: str
    action_label: str
    action_href: str


@dataclass(frozen=True)
class ProfileCompletion:
    percent: int
    completed: int
    total: int
    items: list[CompletionItem]
    student_profile: dict
    section_label: str
    resume_count: int


def profile_completion_for_student(user: dict) -> ProfileCompletion:
    profile = _student_profile(user["id"])
    section_label = _section_label(profile.get("sections") or {})
    skills = _clean_skills(profile.get("skills") or [])
    linkedin_url = str(profile.get("linkedin_url") or "").strip()
    github_url = str(profile.get("github_url") or "").strip()
    resume_count = _resume_count(user["id"])
    has_photo = bool(user.get("avatar_url") or profile_photo_path(user["id"]).exists())

    items = [
        CompletionItem(
            "photo",
            "Photo",
            has_photo,
            "Profile photo uploaded" if has_photo else "Upload a clear profile photo",
            "Upload photo",
            "/student/dashboard",
        ),
        CompletionItem(
            "branch_section",
            "Branch / Section",
            bool(section_label),
            section_label or "Complete attendance signup to link your class section",
            "Open attendance",
            "/attendance",
        ),
        CompletionItem(
            "skills",
            "Skills",
            bool(skills),
            ", ".join(skills[:4]) if skills else "Add 3-8 technical or career skills",
            "Edit profile",
            "/profile",
        ),
        CompletionItem(
            "linkedin",
            "LinkedIn",
            bool(linkedin_url),
            linkedin_url or "Add LinkedIn profile URL",
            "Edit profile",
            "/profile",
        ),
        CompletionItem(
            "github",
            "GitHub",
            bool(github_url),
            github_url or "Add GitHub profile URL",
            "Edit profile",
            "/profile",
        ),
        CompletionItem(
            "resume",
            "Resume",
            resume_count > 0,
            f"{resume_count} ATS analysis saved" if resume_count else "Run one ATS resume analysis",
            "Open ATS",
            "/ats",
        ),
    ]
    completed = sum(1 for item in items if item.complete)
    percent = round((completed / len(items)) * 100) if items else 0
    return ProfileCompletion(
        percent=percent,
        completed=completed,
        total=len(items),
        items=items,
        student_profile={**profile, "skills": skills, "linkedin_url": linkedin_url, "github_url": github_url},
        section_label=section_label,
        resume_count=resume_count,
    )


def update_student_profile_links(user_id: str, skills_text: str, linkedin_url: str, github_url: str) -> tuple[bool, str]:
    skills = _skills_from_text(skills_text)
    linkedin = _normalize_url(linkedin_url)
    github = _normalize_url(github_url)
    if linkedin and "linkedin.com" not in urlparse(linkedin).netloc.lower():
        return False, "LinkedIn URL must be a linkedin.com link."
    if github and "github.com" not in urlparse(github).netloc.lower():
        return False, "GitHub URL must be a github.com link."

    values = {
        "skills": skills,
        "linkedin_url": linkedin or None,
        "github_url": github or None,
    }
    try:
        existing = rest_select("student_profiles", {"select": "id", "profile_id": eq(user_id), "limit": "1"})
        if existing:
            rest_update("student_profiles", {"profile_id": eq(user_id)}, values)
        else:
            rest_insert("student_profiles", {"profile_id": user_id, "roll_number": f"pending-{user_id[:8]}", **values})
    except SupabaseError as exc:
        message = str(exc)
        if "linkedin_url" in message or "github_url" in message or "skills" in message:
            return False, "Supabase migration is required for skills, LinkedIn, and GitHub fields."
        return False, message
    return True, "Profile details updated."


def _student_profile(user_id: str) -> dict:
    select = "id,profile_id,roll_number,skills,linkedin_url,github_url,sections(name,semester,academic_year,branches(name,code),departments(name,code))"
    try:
        rows = rest_select("student_profiles", {"select": select, "profile_id": eq(user_id), "limit": "1"})
        if rows:
            return rows[0]
    except SupabaseError:
        pass
    try:
        rows = rest_select(
            "attendance_students",
            {"select": "profile_id,roll_number,sections(name,semester,academic_year,branches(name,code),departments(name,code))", "profile_id": eq(user_id), "limit": "1"},
        )
        if rows:
            return rows[0]
    except SupabaseError:
        pass
    return {}


def _resume_count(user_id: str) -> int:
    for table, key in (("analyses", "user_id"), ("ats_resumes", "student_id")):
        try:
            return len(rest_select(table, {"select": "id", key: eq(user_id)}))
        except SupabaseError:
            continue
    return 0


def _section_label(section: dict) -> str:
    if not section:
        return ""
    department = section.get("departments") or {}
    branch = section.get("branches") or {}
    parts = []
    if branch.get("code") or branch.get("name"):
        parts.append(str(branch.get("code") or branch.get("name")))
    if section.get("semester"):
        parts.append(f"Sem {section['semester']}")
    if section.get("name"):
        parts.append(f"Sec {section['name']}")
    if not parts and department.get("code"):
        parts.append(str(department["code"]))
    return " / ".join(parts)


def _skills_from_text(value: str) -> list[str]:
    raw_items = str(value or "").replace("\n", ",").split(",")
    return _clean_skills(raw_items)[:12]


def _clean_skills(value: list | tuple) -> list[str]:
    seen = set()
    skills = []
    for item in value:
        text = str(item or "").strip()
        key = text.lower()
        if text and key not in seen:
            skills.append(text)
            seen.add(key)
    return skills


def _normalize_url(value: str) -> str:
    text = str(value or "").strip()
    if not text:
        return ""
    if "://" not in text:
        text = "https://" + text
    return text
