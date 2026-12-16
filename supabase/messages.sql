-- 포트폴리오 방명록: messages 테이블 + RLS
-- 실행 위치: Supabase 대시보드 → SQL Editor → 전체 붙여넣고 Run (1회만)

-- 1. 테이블
create table public.messages (
  id          bigint generated always as identity primary key,
  name        text not null check (char_length(btrim(name)) between 1 and 30),
  content     text not null check (char_length(btrim(content)) between 1 and 500),
  created_at  timestamptz not null default now()
);

-- 최신 글부터 빨리 불러오기 위한 색인
create index messages_created_at_idx on public.messages (created_at desc);

-- 2. RLS 켜기
alter table public.messages enable row level security;

-- 3. 권한: 읽기 + 쓰기(이름·내용 칸만 → 작성시간 조작 불가)
revoke all on public.messages from anon, authenticated;
grant select on public.messages to anon, authenticated;
grant insert (name, content) on public.messages to anon, authenticated;

-- 4. RLS 정책: 누구나 읽기, 누구나 작성
create policy "누구나 읽기"
  on public.messages for select
  to anon, authenticated
  using (true);

create policy "누구나 작성"
  on public.messages for insert
  to anon, authenticated
  with check (true);

-- 수정·삭제 정책은 일부러 만들지 않음 → 방문자는 고치거나 지울 수 없음
-- 지울 글은 대시보드 Table Editor에서 직접 삭제
