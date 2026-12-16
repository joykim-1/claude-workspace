# 오늘 할 일 (todo)

> 작업 시작할 때 Claude Code가 이 파일을 먼저 확인합니다.
> 완료한 항목은 `[x]`로 바꾸고, 한 일 요약은 `progress.md`에 남깁니다.

---

## 2026-12-10

### 작업 환경 구축
- [x] `tasks/` 폴더 + `todo.md`, `progress.md` 만들기
- [x] `SECURITY.md` 비상 매뉴얼 작성
- [x] `README.md` 폴더 구조 정리

### 다음에 정할 것
- [ ] `.env` 파일 보관 위치 정하기 (정해지면 CLAUDE.md·SECURITY.md·README.md에 반영)
- [ ] `SECURITY.md`의 서비스별 메뉴 경로를 실제 화면과 대조해서 확인하기
- [ ] Git 사용 여부 정하기 (쓸 거라면 `.gitignore` 먼저 만들기)

### 날씨·미세먼지 자동 저장 (1~5단계 완료, 6단계 남음)
- [x] 1. API 연결 테스트: Open-Meteo(키 없음)에서 기안동 날씨·미세먼지 1회 받아보기
- [x] 2. 스크립트 작성: `weather/weather.py` (Python 기본 기능만, 추가 설치 없음)
- [x] 3. 수동 실행 → `weather/weather.txt` 내용 확인 (실패 상황 테스트 포함)
- [x] 4. Windows 작업 스케줄러에 "매일 오전 9시" 등록 ← **시스템 변경, 별도 승인**
- [x] 5. 스케줄러로 1회 즉시 실행해서 동작 확인
- [ ] 6. README.md 구조도 갱신 + progress.md 기록

### 날씨 → 디스코드 전송 추가 (A~D·F 완료, E 남음)
- [x] A. (대표님) 디스코드에서 웹훅 만들기 → Windows 환경변수 `DISCORD_WEBHOOK_URL`에 직접 저장
- [x] B. `weather.py` 수정 전 `weather.py.bak` 백업
- [x] C. 전송 기능 추가: 파일 저장 먼저 → 디스코드 전송 (환경변수 없으면 전송만 건너뜀)
- [x] D. 테스트 메시지 1회 전송 ← **외부 발송, 별도 승인**
- [ ] E. SECURITY.md에 디스코드 웹훅 폐기 방법 추가
- [x] F. 위 4단계(작업 스케줄러 등록)와 함께 자동 실행 확인

---

## 2026-12-14

### 웹훅 주소: Windows 환경변수 → `.env` 파일로 이동 (✅ 완료)
- [x] 1. `.env` 위치 정하기 (추천: `claude-workspace\.env`)
- [x] 2. `.gitignore` 만들기 (`.env`·키 파일이 Git에 올라가지 않게 미리 차단)
- [x] 3. `.env` 만들기 — 환경변수 값을 화면에 띄우지 않고 그대로 복사
- [x] 4. `weather.py` 백업 후 `.env`에서 주소 읽도록 수정 (추가 설치 없음)
- [x] 5. 테스트: 주소를 찾는지만 확인(전송 없음) → 원하면 1회 전송 ← **외부 발송, 별도 승인**
- [x] 6. Windows 환경변수 `DISCORD_WEBHOOK_URL` 삭제 ← **시스템 변경, 별도 승인**
- [x] 7. CLAUDE.md `.env` 보관 위치 갱신 + progress.md 기록

### 포트폴리오 웹페이지 (✅ 완료)
- [x] 1. 내용 정리: `docs\resume_sample (1).pdf`(샘플 이력서, 김수민)에서 이름·직업·연락처
  - 자기소개: PDF에 없음 → 경력·관심 분야로 2~3문장 작성
  - 경력 3개: PDF 2개(테크노바, 리브랜드) + 임의 1개(대학 시절 마케팅 에이전시 인턴)
- [x] 2. `portfolio/index.html` 파일 1개로 작성 (인터넷 연결 없이 열림, 외부 업로드 없음)
- [x] 3. 디자인: 깔끔한 흰 바탕 + PDF와 같은 청록색 포인트, 휴대폰·PC 화면 폭에 맞춰 배치
- [x] 4. 확인: 휴대폰·PC 크기로 화면 캡처해서 깨짐 없는지 점검
- [x] 5. 브라우저로 열기 + progress.md 기록

---

## 2026-12-15

### claude-workspace → GitHub 비공개(private) 저장소 올리기 (✅ 완료)
- [x] 0. 사전 점검: 비밀값 검색 → 없음 (`.env`는 기존 `.gitignore`로 이미 차단)
- [x] 1. `.gitignore` 보강: 제외 항목 추가 (`.bak` 백업 파일 등, 대표님 결정에 따라)
- [x] 2. `README.md` 폴더 구조 갱신 (weather·portfolio·docs 반영) — 수정 전 `README.md.bak` 백업
- [x] 3. `git init` + 이 저장소에만 쓸 커밋 작성자 이름·이메일 설정 (GitHub 비공개용 noreply 주소)
- [x] 4. 올라갈 파일 목록 확인 → `.env`가 빠졌는지 검증 후 대표님께 보여드리기
- [x] 5. 첫 커밋 `Initial setup`
- [x] 6. GitHub에 private 저장소 `claude-workspace` 생성 + 업로드 ← **외부 업로드, 별도 승인**
- [x] 7. GitHub에서 private 상태·파일 목록 확인 + progress.md 기록

---

## 작성 규칙
- 3단계 이상 걸리는 작업은 여기에 **계획부터** 적고, 대표님 OK 받은 뒤 실행
- 한 줄에 한 가지 일만
- 날짜별로 `## YYYY-MM-DD` 제목 아래에 정리

### 포트폴리오 라이트/다크 전환 버튼 (브랜치 작업) (✅ 완료)
- [x] 1. 새 브랜치 `feature/theme-toggle` 만들기
- [x] 2. `portfolio/index.html`에 라이트 색상 + ☀️/🌙 버튼 추가 (기본 다크, 선택 기억)
- [x] 3. PC·휴대폰 크기, 다크·라이트 둘 다 화면 캡처로 확인 → 대표님께 보여드리기
- [x] 4. 대표님 OK 후 main에 머지
- [x] 5. GitHub에 푸시 + progress.md 기록

---

## 2026-12-16

### 포트폴리오 웹 배포 (Vercel, 대표님이 직접 배포)
- [ ] 0. 내용 결정: 샘플(김수민) 그대로 공개할지 / 본인 내용으로 바꿀지. LinkedIn 링크(실존 계정일 수 있음) 제거 또는 교체
- [ ] 1. (대표님) Vercel 가입 → GitHub 저장소 `claude-workspace` 가져오기(Import)
- [x] 2a. 저장소 맨 위 `vercel.json` 추가 (`outputDirectory: portfolio`) → main 커밋·푸시 (9d56c16)
- [ ] 2b. (대표님) Root Directory는 비워둔 채(저장소 맨 위) → Deploy
- [ ] 3. 배포 주소 접속 확인: PC·휴대폰 크기, 다크·라이트 전환 + progress.md 기록
- 참고: 저장소는 비공개 유지. 인터넷에는 `portfolio` 폴더만 공개됨

### 포트폴리오 방명록 (Supabase) — 진행 중 (대표님 OK 2026-12-16)
- [x] 1. `.env.local` 만들기: `SUPABASE_URL`, `SUPABASE_ANON_KEY` (기존 `.gitignore`의 `.env.*`로 이미 차단됨 — 확인 완료)
- [x] 2. `.gitignore`에 `portfolio/config.js` 추가 (키가 들어가는 생성 파일)
- [x] 3. `scripts/build-config.js`: `.env.local`(로컬) 또는 Vercel 환경변수 → `portfolio/config.js` 생성. 추가 설치 없음(Node 기본 기능만)
- [x] 4. `supabase/messages.sql`: messages 테이블(id, name, content, created_at) + RLS(누구나 읽기·쓰기, 수정·삭제 불가) + 글자 수 제한
- [x] 5. (대표님) Supabase SQL Editor에서 4번 실행
- [x] 6. `portfolio/index.html` 백업(.bak) 후 맨 아래에 방명록 폼 + 목록 추가 (다크·라이트 색 맞춤, 외부 라이브러리 없이 fetch 사용, 글은 textContent로 표시)
- [ ] 7. 로컬 테스트: config 생성 → 로컬 서버(`python -m http.server`)로 열기 → 목록 불러오기 확인 → 글 1개 작성 테스트 ← **외부 저장, 별도 승인**
- [x] 8. PC·휴대폰 크기, 다크·라이트 화면 캡처 확인 → 대표님께 보여드리기
- [x] 9. `vercel.json`에 buildCommand 추가 + (대표님) Vercel 환경변수 2개 입력 안내
- [x] 10. 커밋·푸시 ← **대표님 승인 후**
