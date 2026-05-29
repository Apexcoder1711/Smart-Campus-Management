# Smart Campus Management Platform

A unified, AI-enabled campus management platform built with FastAPI, Supabase, Jinja2 templates, and modular Python services. The application acts as a single role-based portal for students, teachers, administrators, and alumni, bringing attendance, timetable generation, resume analysis, quiz generation, events, and mentorship workflows into one web interface.

The project is designed as a production-oriented campus shell: authentication, authorization, database access, dashboards, module navigation, analytics, and user workflows are handled centrally, while AI features are implemented as integrated platform modules.

## Table of Contents

- [Project Overview](#project-overview)
- [Application Screenshots](#application-screenshots)
- [Core Capabilities](#core-capabilities)
- [Role-Based Access](#role-based-access)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Implementation Details](#implementation-details)
- [Database Design](#database-design)
- [Project Structure](#project-structure)
- [Environment Configuration](#environment-configuration)
- [Local Setup](#local-setup)
- [Running the Application](#running-the-application)
- [Docker Deployment](#docker-deployment)
- [Testing](#testing)
- [Security Model](#security-model)
- [Future Enhancements](#future-enhancements)

## Project Overview

Smart Campus Management Platform solves a common problem in educational institutions: operational features are usually separated across different tools. This project combines those workflows into one authenticated platform.

The platform currently supports:

- Secure login through Supabase Auth.
- Role-based dashboards for students, teachers, admins, and alumni.
- Face recognition based attendance workflows.
- Teacher attendance review and manual correction before final save.
- Student attendance details and CSV reports.
- Admin attendance analytics.
- AI timetable generation with room, teacher, section, and slot collision handling.
- Resume scoring and job-description matching for students.
- Study-material upload and quiz generation.
- Alumni mentorship requests, chat, attachments, notifications, and opportunity posts.
- Event creation and student registration.
- Profile completion and profile photo management.
- Centralized module launcher and health/status-oriented module catalog.

## Application Screenshots

The following screenshots show the implemented platform UI across major roles and workflows.

### Student Portal

Student profile completion tracks academic identity, profile photo, career links, skills, and ATS readiness.

![Student profile completion](docs/screenshots/student-profile.png)

Student attendance view shows biometric verification, section mapping, attendance percentage, and profile-linked academic details.

![Student attendance portal](docs/screenshots/student-attendance.png)

Student timetable view displays the latest published class schedule with sections, subjects, teachers, rooms, periods, and lunch break.

![Student timetable](docs/screenshots/student-timetable.png)

### Teacher Portal

Teacher dashboard provides quick access to attendance capture, teaching timetable, events, and daily teaching schedule.

![Teacher dashboard](docs/screenshots/teacher-dashboard.png)

### Admin Portal

Admin dashboard gives a role-specific operational control center for users, analytics, timetable, events, and alumni post review.

![Admin dashboard](docs/screenshots/admin-dashboard.png)

Platform analytics summarizes Supabase-backed counts for users, ATS analyses, quiz attempts, events, and alumni posts.

![Admin analytics](docs/screenshots/admin-analytics.png)

Admin mentorship moderation tracks pending alumni approvals, student mentorship requests, active connections, and message activity.

![Admin mentorship moderation](docs/screenshots/admin-mentorship.png)

### Smart Campus AI Assistant

The in-app AI assistant is available from the dashboard shell and provides role-aware guidance for analytics, users, mentorship, timetable, attendance, and platform workflows.

![Smart Campus AI assistant](docs/screenshots/smart-campus-ai-assistant.png)

### Alumni Portal

Alumni dashboard gives mentors shortcuts to publish jobs or internships and respond to student connection requests.

![Alumni dashboard](docs/screenshots/alumni-dashboard.png)

Alumni Student Connect supports verified mentor workflows, request pipelines, mentee lists, live chat, unread counts, and clear chat controls.

![Alumni student connect](docs/screenshots/alumni-connect.png)

## Core Capabilities

### Authentication and Sessions

- Uses Supabase Auth for email/password login.
- Stores authenticated user context in FastAPI session middleware.
- Loads role, name, email, profile details, and active status from the `profiles` table.
- Clears stale sessions on the login page so opening the platform always starts from the login screen.
- Redirects users to their role-specific dashboard only after successful login.

### Role-Based Dashboards

Each user role has its own navigation and dashboard cards:

| Role | Dashboard | Main Features |
| --- | --- | --- |
| Student | `/student/dashboard` | Attendance, timetable, ATS resume scorer, quiz practice, events, alumni connect |
| Teacher | `/teacher/dashboard` | Attendance sessions, teaching profile, timetable, events |
| Admin | `/admin/dashboard` | User management, analytics, attendance analytics, timetable generation, events |
| Alumni | `/alumni/dashboard` | Student connect, mentorship, jobs, internships, guidance posts |

### AI Attendance System

The attendance module supports both student and teacher workflows:

- Student face signup with live/captured image.
- Face login for recognized students.
- Teacher class attendance marking through uploaded class images.
- Face recognition matching against stored student embeddings.
- Review screen before attendance is finalized.
- Manual corrections with reasons.
- Attendance session history.
- Student-wise and subject-wise attendance reports.
- Admin analytics with attendance percentages and session summaries.
- CSV export for teachers, students, and admins.

### AI Timetable Generator

The timetable module is integrated directly into the platform:

- Admin can generate a timetable for a selected day.
- Generator uses departments, branches, sections, subjects, teachers, rooms, and time slots.
- Prevents common scheduling conflicts such as:
  - Same teacher assigned to multiple classes in the same slot.
  - Same room assigned to multiple sections at the same time.
  - Section timetable clashes.
- Supports timetable publish flow.
- Students and teachers can view the latest relevant timetable.

### ATS Resume Scorer

The ATS module allows students to analyze resumes:

- Upload resume files.
- Parse resume content.
- Run resume analysis using NLP and embedding models.
- Optionally compare resume against a job description.
- Generate structured feedback, strengths, gaps, and recommendations.
- Save analysis history.
- Export analysis as PDF.

### Quiz / Notes-to-Test Module

The quiz module converts study material into practice questions:

- Upload PDF/DOCX/text-based material.
- Extract and process document content.
- Split material into chapters.
- Generate quiz questions by chapter.
- Supports difficulty and question type options.
- Includes local fallback generation logic when external LLM generation is unavailable.

### Alumni Connect and Opportunities

The alumni module supports mentorship and career guidance:

- Students can request mentorship from alumni.
- Alumni can accept or reject requests.
- Accepted requests create mentorship connections.
- Real-time style chat endpoints support message polling and sending.
- Attachments are supported with file type and size restrictions.
- Messages can be edited or deleted.
- Users receive mentorship notifications.
- Alumni can post jobs, internships, and guidance opportunities.
- Admin can review and remove alumni posts.

### Events and Seminars

- Admin can create campus events and seminars.
- Students can view and register for events.
- Registration counts are tracked.

### Profile Management

- Student profile page supports skills, LinkedIn, and GitHub details.
- Profile photo upload is supported.
- If no photo exists, an initials-based avatar is generated dynamically.

## Role-Based Access

Role checks are enforced with FastAPI dependencies.

Main role constants are defined in:

```text
app/core/roles.py
```

The central role dependency is:

```python
require_role(...)
```

This dependency blocks users from accessing routes outside their allowed role and redirects unauthorized access to the forbidden page.

## Technology Stack

| Layer | Technology |
| --- | --- |
| Backend | FastAPI |
| Server | Uvicorn |
| Templates | Jinja2 |
| Frontend | HTML, CSS, Vanilla JavaScript |
| Auth | Supabase Auth |
| Database | Supabase PostgreSQL |
| API Access | Supabase REST API |
| Sessions | Starlette SessionMiddleware |
| AI/NLP | Groq/OpenAI compatible APIs, spaCy, sentence-transformers |
| Face Recognition | dlib, face recognition models |
| Document Processing | pdfplumber, PyMuPDF, PyPDF2, python-docx |
| Reports | ReportLab, WeasyPrint |
| Testing | Pytest, HTTPX |
| Deployment | Docker, Docker Compose |
| Automation | PowerShell scripts |

## System Architecture

The application follows a modular FastAPI architecture:

```text
Smart-campus-management/
├── app/
│   ├── main.py                  # FastAPI application factory and router registration
│   ├── auth/                    # Login, logout, session, role dependencies
│   ├── core/                    # Business logic, config, data access, AI services
│   ├── routes/                  # HTTP route handlers
│   ├── static/                  # CSS and JavaScript assets
│   └── templates/               # Jinja2 pages
├── data/                        # Local runtime files and generated uploads
├── scripts/                     # PowerShell startup scripts
├── supabase/                    # SQL schema and migration files
├── tests/                       # Automated test suite
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

Request flow:

```text
Browser
  -> FastAPI route
  -> Session/auth dependency
  -> Role authorization
  -> Core service function
  -> Supabase REST API or local runtime data
  -> Jinja2 template / JSON / CSV / PDF response
```

## Implementation Details

### Application Entry Point

File:

```text
app/main.py
```

Responsibilities:

- Creates the FastAPI app.
- Validates production configuration.
- Adds session middleware.
- Registers global exception handlers.
- Mounts `/static`.
- Includes all feature routers.

### Configuration

File:

```text
app/core/config.py
```

Configuration is loaded from:

1. Environment variables.
2. `.env`.
3. `secrets.toml` or Streamlit-style secrets files for legacy local setups.

Production mode validates critical values before startup.

### Supabase Client Layer

File:

```text
app/core/supabase_client.py
```

This project uses a lightweight REST wrapper instead of relying on a full Supabase Python SDK. It implements:

- Password login.
- Admin auth user creation.
- Table select, insert, update, and delete.
- Friendly error handling.
- Query helpers such as `eq()` and `in_()`.

### User Management

File:

```text
app/core/users.py
```

Responsibilities:

- Authenticate users.
- Load users by email or ID.
- Convert database profile rows into safe public user objects.
- Create users through Supabase Admin Auth.
- Create alumni signup requests.
- Activate or deactivate users.
- Count active users by role.

### Attendance Implementation

Important files:

```text
app/routes/attendance.py
app/core/attendance.py
app/core/face_bridge.py
app/core/face_ai/pipeline.py
app/core/attendance_email.py
```

The attendance implementation separates HTTP routing from business logic. Routes collect form/file inputs and call service functions. Core attendance logic handles:

- Student registration.
- Face embedding storage.
- Face login.
- Class roster resolution.
- Class photo analysis.
- Attendance review payloads.
- Final attendance persistence.
- Audit trail creation.
- CSV reporting.
- Admin analytics.

### Timetable Implementation

Important files:

```text
app/routes/timetable.py
app/core/timetable_generator.py
app/core/timetable_view.py
app/core/timetable_sync.py
```

The generator loads source data from Supabase, ensures required rooms and slots exist, builds timetable entries, and stores runs with versioning. A generated timetable can be reviewed and then published.

### ATS Implementation

Important files:

```text
app/routes/ats.py
app/core/ats/runtime.py
app/core/ats/services/resume_parser.py
app/core/ats/services/resume_analyzer.py
app/core/ats/services/jd_matcher.py
app/core/ats/services/pdf_export.py
app/core/ats/database/analyses.py
```

The ATS flow:

1. Student uploads a resume.
2. Resume text is extracted.
3. NLP and embedding models are loaded.
4. Resume analysis runs.
5. Result is normalized to JSON-compatible data.
6. Analysis is saved to Supabase.
7. Student can view history or export a PDF report.

### Quiz Implementation

Important files:

```text
app/routes/quiz.py
app/core/quiz/services/file_utils.py
app/core/quiz/services/llm_utils.py
app/core/quiz/database/quizzes.py
```

The quiz flow:

1. Student uploads study material.
2. File content is extracted.
3. Content is divided into chapters.
4. Chapter data is saved.
5. Student generates quiz questions from a selected chapter.
6. Questions are rendered in the attempt page or returned through the API endpoint.

### Alumni Mentorship Implementation

Important files:

```text
app/routes/alumni.py
app/core/alumni.py
app/core/alumni_mentorship.py
app/static/js/alumni-connect.js
```

The mentorship module handles request lifecycle, chat connections, messages, notifications, attachments, and admin visibility.

### Module Catalog

File:

```text
app/core/module_catalog.py
```

The module catalog defines available platform modules, allowed roles, display metadata, launch URLs, and health checks. Some modules are platform-native, while others can be represented as placeholders or external modules.

## Database Design

The main schema is located at:

```text
supabase/schema.sql
```

Key database groups:

- Authentication-linked profiles:
  - `profiles`
  - `student_profiles`
  - `teacher_profiles`
  - `admin_profiles`
  - `alumni_profiles`

- Academic structure:
  - `departments`
  - `branches`
  - `sections`
  - `subjects`
  - `subject_sections`

- Attendance:
  - `attendance_students`
  - `attendance_sessions`
  - `attendance_records`
  - `attendance_audit_logs`
  - `email_logs`

- Timetable:
  - `timetable_rooms`
  - `timetable_time_slots`
  - `timetable_courses`
  - `timetable_course_teachers`
  - `timetable_runs`
  - `timetable_entries`
  - `timetable_notifications`

- ATS:
  - `ats_resumes`
  - `ats_job_descriptions`
  - `ats_analyses`

- Quiz:
  - `documents`
  - `chapters`
  - `questions`
  - `quiz_attempts`

- Events:
  - `events`
  - `event_registrations`

- Alumni and mentorship:
  - `alumni_posts`
  - `alumni_messages`
  - `alumni_mentorship_requests`
  - `alumni_mentorship_connections`
  - `alumni_mentorship_messages`
  - `alumni_mentorship_notifications`

The schema also enables Row Level Security and defines policies for authenticated users, owners, participants, teachers, and admins.

## Project Structure

```text
app/
├── auth/
│   ├── routes.py                # Login, logout, alumni signup, forbidden page
│   └── session.py               # Session helpers and role guard
├── core/
│   ├── config.py                # Settings and environment loading
│   ├── supabase_client.py       # Supabase REST/Auth wrapper
│   ├── users.py                 # User/profile operations
│   ├── attendance.py            # Attendance business logic
│   ├── timetable_generator.py   # Timetable generation
│   ├── alumni_mentorship.py     # Mentorship and chat logic
│   ├── ats/                     # ATS resume analysis package
│   └── quiz/                    # Quiz generation package
├── routes/
│   ├── admin.py
│   ├── alumni.py
│   ├── ats.py
│   ├── attendance.py
│   ├── dashboard.py
│   ├── events.py
│   ├── modules.py
│   ├── profile.py
│   ├── quiz.py
│   ├── teacher.py
│   └── timetable.py
├── static/
│   ├── css/
│   └── js/
└── templates/
    ├── admin/
    ├── alumni/
    ├── ats/
    ├── attendance/
    ├── auth/
    ├── dashboard/
    ├── events/
    ├── modules/
    ├── profile/
    ├── quiz/
    ├── teacher/
    └── timetable/
```

## Environment Configuration

Create a `.env` file in the project root.

Required for production:

```env
APP_ENV=production
PLATFORM_SESSION_SECRET=replace-with-a-strong-secret
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
```

Optional:

```env
DEBUG=0
SESSION_HTTPS_ONLY=true
GROQ_API_KEY=your-groq-key
OPENAI_API_KEY=your-openai-key
OLLAMA_BASE_URL=http://127.0.0.1:11434
```

Module-related variables can also be configured if external services are used:

```env
ALUMNI_URL=http://127.0.0.1:8505
ALUMNI_START_COMMAND=
```

Do not commit real `.env` or `secrets.toml` files with production credentials.

## Local Setup

### 1. Clone and open the project

```powershell
cd "C:\path\to\Smart-campus-management"
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure Supabase

1. Create a Supabase project.
2. Open the Supabase SQL Editor.
3. Run:

```text
supabase/schema.sql
```

4. Run additional migration files if needed:

```text
supabase/shared_attendance_source.sql
supabase/alumni_mentorship.sql
supabase/ats_analyses.sql
supabase/student_profile_completion.sql
```

5. Create the first admin user in Supabase Auth.
6. Insert a matching row in `public.profiles` with:

```text
role = 'admin'
is_active = true
```

## Running the Application

### Start the platform

```powershell
.\scripts\start-platform.ps1
```

The platform runs at:

```text
http://127.0.0.1:9000
```

### Manual run command

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 9000
```

### Start external module services

If sibling modules are available in the workspace, run:

```powershell
.\scripts\start-modules.ps1
```

This script attempts to start related modules such as timetable, ATS frontend, and notes-to-test frontend from sibling directories.

## Docker Deployment

Build and run with Docker Compose:

```bash
docker-compose up --build
```

The Docker service:

- Builds from `Dockerfile`.
- Runs Uvicorn on port `9000`.
- Loads environment values from `.env`.
- Mounts `./data` into the container for runtime data persistence.

## Testing

Run the full test suite:

```powershell
.\.venv\Scripts\python.exe -m pytest
```

Run a focused test file:

```powershell
.\.venv\Scripts\python.exe -m pytest tests\test_rbac.py
```

Current test coverage includes:

- Login and role-based access control.
- ATS route protection and internal module redirects.
- Groq parser fallback behavior.
- Attendance roster matching.
- Attendance review save behavior.
- Face matching threshold and ambiguity handling.

## Security Model

The project uses multiple layers of security:

- Supabase Auth for identity.
- FastAPI session middleware for web session state.
- Role-based route guards.
- Active/inactive user validation on every protected request.
- Supabase Row Level Security policies.
- Service role key restricted to server-side operations.
- Attachment file extension blocklist for mentorship uploads.
- Attachment size limit.
- Safe local file path resolution for attachment downloads.
- Production startup validation for required secrets.

Important deployment recommendations:

- Use a strong `PLATFORM_SESSION_SECRET`.
- Set `APP_ENV=production`.
- Set `SESSION_HTTPS_ONLY=true` behind HTTPS.
- Never expose `SUPABASE_SERVICE_ROLE_KEY` to frontend code.
- Keep `.env` and `secrets.toml` out of version control.

## Known Operational Notes

- Face recognition dependencies can be platform-sensitive. Ensure the Python version and binary packages are compatible with the target machine.
- LLM-based modules require valid API keys unless local fallback generation is sufficient.
- Supabase schema must be applied before using login, dashboards, attendance, ATS, quiz, or mentorship workflows.
- The platform should be opened from `/login`; stale sessions are cleared when the login page is loaded.

## Future Enhancements

Possible improvements:

- Add password reset and email verification flows.
- Add admin UI for departments, branches, subjects, and sections.
- Add live camera attendance capture directly inside teacher workflow.
- Add WebSocket-based alumni chat instead of polling.
- Add richer analytics dashboards with trend charts.
- Add CI pipeline for automated tests.
- Add API documentation examples for all JSON endpoints.
- Add production deployment guide for cloud platforms.

## License

This repository is intended for academic and institutional project use. Add a formal license file before publishing or distributing the project publicly.
