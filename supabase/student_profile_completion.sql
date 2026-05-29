alter table public.student_profiles
add column if not exists skills text[] not null default '{}',
add column if not exists linkedin_url text,
add column if not exists github_url text;

create index if not exists idx_student_profiles_skills
on public.student_profiles using gin (skills);
