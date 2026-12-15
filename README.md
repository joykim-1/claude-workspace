# 📂 claude-workspace

대표님의 Claude Code 작업 폴더입니다.
Claude Code는 이 폴더에서 일할 때 `CLAUDE.md`의 규칙을 자동으로 읽고 따릅니다.

- **위치:** `C:\Users\hero1\Desktop\claude-workspace`
- **만든 날:** 2026-12-10
- **GitHub:** 비공개(private) 저장소로 백업 (2026-12-15~)

---

## 🗂️ 폴더 구조

```
claude-workspace/
├── CLAUDE.md            ← Claude Code 지침서 (규칙·소통 방식)
├── SECURITY.md          ← 🚨 키 노출 비상 매뉴얼
├── README.md            ← 지금 보고 있는 안내 파일
├── .gitignore           ← GitHub에 올리지 않을 파일 목록
├── .env                 ← 🔒 비밀값 보관 (GitHub에 안 올라감)
│
├── tasks/               ← 작업 기록
│   ├── todo.md          ← 오늘 할 일 (체크리스트)
│   └── progress.md      ← 한 일 기록 (추가만 하고 지우지 않음)
│
├── weather/             ← 날씨·미세먼지 자동 알림
│   ├── weather.py       ← 매일 오전 9시 실행 → 파일 저장 + 디스코드 전송
│   └── weather.txt      ← 날씨 기록 (자동 생성, GitHub에 안 올라감)
│
├── portfolio/           ← 포트폴리오 웹페이지
│   └── index.html       ← 브라우저로 열면 바로 보임 (인터넷 연결 불필요)
│
└── docs/                ← 참고 자료 (샘플)
    ├── resume_sample (1).pdf   ← 샘플 이력서 (포트폴리오 원본)
    └── sales.csv               ← 샘플 매출 데이터
```

---

## 📄 파일별 역할

| 파일 | 하는 일 | 누가 고치나 |
|---|---|---|
| `CLAUDE.md` | Claude Code가 지켜야 할 규칙. 보안·위험 작업·소통 방식 등 | 대표님 (빈칸 직접 채우기) |
| `SECURITY.md` | API 키가 새어 나갔을 때 따라 할 순서 (폐기 → 재발급 → 교체 → 기록 확인) | 대표님 + Claude |
| `README.md` | 폴더 안내도 | Claude (파일 추가 시 갱신) |
| `.gitignore` | 비밀값·백업·자동 기록 파일이 GitHub에 올라가지 않게 막음 | Claude (추가 시 대표님 확인) |
| `.env` | 디스코드 웹훅 주소(`DISCORD_WEBHOOK_URL`) 보관 | 대표님만 (절대 공유 금지) |
| `tasks/todo.md` | 오늘 할 일. 작업 시작 시 확인 | Claude가 적고, 대표님이 OK |
| `tasks/progress.md` | 한 일 요약. 작업 끝날 때 아래에 추가 | Claude |
| `weather/weather.py` | Open-Meteo에서 날씨·미세먼지를 받아 저장하고 디스코드로 전송 | Claude (수정 전 백업) |
| `portfolio/index.html` | 샘플 이력서로 만든 1페이지 포트폴리오 | Claude |

---

## 🚫 GitHub에 올라가지 않는 파일

`.gitignore`에 적혀 있어서 자동으로 빠집니다.

| 종류 | 예시 | 이유 |
|---|---|---|
| 비밀값 | `.env`, `*.key`, `*.pem`, `id_rsa*` | 새어 나가면 남이 내 계정·채널을 쓸 수 있음 |
| 백업 파일 | `*.bak` | Git이 변경 기록을 따로 남김 |
| 자동 기록 | `weather/weather.txt` | 매일 바뀌고 동네 이름이 들어 있음 |
| 임시 파일 | `__pycache__/`, `Thumbs.db` | 프로그램이 자동으로 만드는 파일 |

---

## 🔁 하루 작업 흐름

1. **시작:** Claude가 `tasks/todo.md` 확인
2. **계획:** 3단계 이상 걸리는 일은 `todo.md`에 계획 → 대표님 OK
3. **실행:** 한 단계씩 진행하고 매번 결과 확인
4. **마무리:** 완료 항목 체크 → `tasks/progress.md`에 기록

---

## 🔒 꼭 기억할 것

- `.env` 파일(비밀값 보관용)은 **절대 공유·업로드 금지**
- 키가 새어 나간 것 같으면 Claude에게 **"키 노출 의심"** 이라고 말하기 → `SECURITY.md` 순서대로 진행
- 삭제·덮어쓰기 같은 되돌릴 수 없는 작업은 Claude가 **먼저 물어봄**
- GitHub 저장소는 **비공개(private)** 유지. 공개로 바꾸기 전에 동네 좌표(`weather.py`) 등 개인정보를 먼저 점검

---

*새 폴더·파일이 생기면 위 구조도를 함께 갱신합니다.*
