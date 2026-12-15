"""
화성시 기안동 날씨 + 미세먼지를 가져와 weather.txt 에 이어서 저장합니다.

- 데이터: Open-Meteo (무료, API 키 불필요)
  * 날씨: https://api.open-meteo.com
  * 미세먼지: https://air-quality-api.open-meteo.com (CAMS 예측 모델 값, 측정소 실측 아님)
- 디스코드 전송: claude-workspace/.env 의 DISCORD_WEBHOOK_URL 로 같은 내용을 채널로 보냄
  (없으면 전송만 건너뜀. 웹훅 주소는 비밀값이라 코드·로그에 남기지 않음)
- Python 기본 기능만 사용 (추가 설치 없음)
- 실행: python weather.py
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

# ── 설정 ────────────────────────────────────────────
PLACE = "화성시 기안동"
LAT, LON = 37.2242, 126.9793  # OpenStreetMap 기준 기안동 좌표
OUTPUT = Path(__file__).resolve().parent / "weather.txt"  # 스크립트와 같은 폴더
ENV_FILE = Path(__file__).resolve().parent.parent / ".env"  # claude-workspace\.env (비밀값)
TIMEOUT = 15   # 초
RETRIES = 3    # 실패 시 재시도 횟수

WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={LAT}&longitude={LON}"
    "&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m"
    "&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code"
    "&timezone=Asia%2FSeoul&forecast_days=1&wind_speed_unit=ms"
)
AIR_URL = (
    "https://air-quality-api.open-meteo.com/v1/air-quality"
    f"?latitude={LAT}&longitude={LON}"
    "&current=pm10,pm2_5&timezone=Asia%2FSeoul"
)

# WMO 날씨 코드 → 한국어
WEATHER_CODES = {
    0: "맑음", 1: "대체로 맑음", 2: "구름 조금", 3: "흐림",
    45: "안개", 48: "짙은 안개(서리)",
    51: "약한 이슬비", 53: "이슬비", 55: "강한 이슬비",
    56: "약한 어는 이슬비", 57: "어는 이슬비",
    61: "약한 비", 63: "비", 65: "강한 비",
    66: "약한 어는 비", 67: "어는 비",
    71: "약한 눈", 73: "눈", 75: "강한 눈", 77: "싸락눈",
    80: "약한 소나기", 81: "소나기", 82: "강한 소나기",
    85: "약한 눈보라", 86: "강한 눈보라",
    95: "뇌우", 96: "뇌우(우박)", 99: "강한 뇌우(우박)",
}


def grade_pm10(v):
    """환경부 미세먼지(PM10) 예보 등급"""
    if v <= 30: return "좋음"
    if v <= 80: return "보통"
    if v <= 150: return "나쁨"
    return "매우나쁨"


def grade_pm25(v):
    """환경부 초미세먼지(PM2.5) 예보 등급"""
    if v <= 15: return "좋음"
    if v <= 35: return "보통"
    if v <= 75: return "나쁨"
    return "매우나쁨"


def fetch_json(url):
    """URL에서 JSON을 받아옵니다. 실패하면 잠깐 쉬고 다시 시도합니다."""
    last_error = None
    for attempt in range(1, RETRIES + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "weather-script"})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:  # 네트워크 오류, 시간 초과 등
            last_error = e
            if attempt < RETRIES:
                time.sleep(10 * attempt)
    raise RuntimeError(f"{RETRIES}회 시도 실패: {last_error}")


def read_env_file(path):
    """.env 파일을 읽어 {이름: 값} 으로 돌려줍니다. (추가 설치 없이 직접 읽음)
    빈 줄과 # 으로 시작하는 줄은 무시합니다."""
    values = {}
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
    except OSError:
        return values
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        values[name.strip()] = value.strip().strip('"').strip("'")
    return values


def get_webhook_url():
    """웹훅 주소를 claude-workspace\\.env 에서 읽습니다.
    .env 에 없으면 실행 중인 환경변수에서 한 번 더 찾아봅니다."""
    url = read_env_file(ENV_FILE).get("DISCORD_WEBHOOK_URL", "")
    return url or os.environ.get("DISCORD_WEBHOOK_URL", "").strip()


def send_discord(text):
    """디스코드 채널로 전송합니다.
    돌려주는 값: "skip"(웹훅 없음), "ok"(성공), 또는 실패 이유 문자열.
    실패 이유에는 웹훅 주소가 절대 들어가지 않게 합니다."""
    url = get_webhook_url()
    if not url:
        return "skip"
    if not url.startswith(("https://discord.com/api/webhooks/",
                           "https://discordapp.com/api/webhooks/")):
        return "웹훅 주소 형식이 이상함 (환경변수 값 확인 필요)"

    body = json.dumps({"content": text[:2000]}).encode("utf-8")  # 디스코드 최대 2000자
    last_error = "알 수 없음"
    for attempt in range(1, RETRIES + 1):
        try:
            req = urllib.request.Request(
                url, data=body, method="POST",
                headers={"Content-Type": "application/json",
                         "User-Agent": "weather-script"},
            )
            with urllib.request.urlopen(req, timeout=TIMEOUT):
                return "ok"
        except urllib.error.HTTPError as e:
            last_error = f"HTTP {e.code}"
            if e.code in (401, 403, 404):  # 웹훅이 삭제됐거나 주소가 틀림 → 재시도 의미 없음
                return f"{last_error} (웹훅이 삭제됐거나 주소가 틀림)"
        except Exception as e:  # 네트워크 오류, 시간 초과 등
            last_error = type(e).__name__
        if attempt < RETRIES:
            time.sleep(10 * attempt)
    return f"{RETRIES}회 시도 실패: {last_error}"


def build_report(now):
    w = fetch_json(WEATHER_URL)
    a = fetch_json(AIR_URL)

    cur, day, air = w["current"], w["daily"], a["current"]
    sky = WEATHER_CODES.get(cur["weather_code"], f"알 수 없음({cur['weather_code']})")
    sky_day = WEATHER_CODES.get(day["weather_code"][0], "알 수 없음")
    pm10, pm25 = air["pm10"], air["pm2_5"]

    text = "\n".join([
        f"[{now:%Y-%m-%d %H:%M}] {PLACE}",
        f"날씨: 지금 {sky} / 오늘 전체 {sky_day}",
        f"기온: 현재 {cur['temperature_2m']}℃ (체감 {cur['apparent_temperature']}℃)"
        f" / 최저 {day['temperature_2m_min'][0]}℃, 최고 {day['temperature_2m_max'][0]}℃",
        f"강수확률: {day['precipitation_probability_max'][0]}%"
        f" / 습도 {cur['relative_humidity_2m']}% / 바람 {cur['wind_speed_10m']}m/s",
        f"미세먼지(PM10): {pm10:.0f}㎍/㎥ {grade_pm10(pm10)}"
        f" / 초미세먼지(PM2.5): {pm25:.0f}㎍/㎥ {grade_pm25(pm25)}",
        "※ 미세먼지는 예측 모델 값이라 에어코리아 측정값과 다를 수 있음",
    ])
    return text


def grade_icon(line):
    """미세먼지 등급 옆에 색 동그라미 (환경부 색: 좋음 파랑, 보통 초록, 나쁨 주황, 매우나쁨 빨강)"""
    line = line.replace("매우나쁨", "매우나쁨 🔴")
    line = line.replace(" 나쁨", " 나쁨 🟠")
    line = line.replace("보통", "보통 🟢")
    return line.replace("좋음", "좋음 🔵")


def decorate_for_discord(text):
    """디스코드용으로 미세먼지 등급 색 동그라미만 붙입니다. (파일·화면 출력은 글자 그대로)
    아이콘은 최소한으로: 대표님 요청 (2026-12-14)"""
    out = []
    for line in text.split("\n"):
        if line.startswith("미세먼지"):
            out.append(grade_icon(line))
        elif line.startswith("※"):
            continue  # 안내 문구는 디스코드에선 뺌 (weather.txt 에는 남음)
        else:
            out.append(line)
    return "\n".join(out)


def main():
    # Windows 콘솔(cp949)에서 특수문자 출력 시 멈추지 않도록 UTF-8 + 대체문자 처리
    if sys.stdout is not None and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    now = datetime.now()
    try:
        text = build_report(now)
        ok = True
    except Exception as e:
        text = f"[{now:%Y-%m-%d %H:%M}] {PLACE}\n[실패] 가져오기 실패: {e}"
        ok = False

    # 1) 파일 저장이 먼저 (디스코드가 실패해도 기록은 남도록)
    with OUTPUT.open("a", encoding="utf-8") as f:
        f.write(text + "\n\n")

    # 2) 디스코드 전송 (가져오기 실패 알림도 같이 보냄)
    result = send_discord(decorate_for_discord(text))
    if result == "skip":
        note = "디스코드: 전송 건너뜀 (.env 에 DISCORD_WEBHOOK_URL 없음)"
    elif result == "ok":
        note = "디스코드: 전송 완료"
    else:
        note = f"디스코드: [실패] {result}"
        ok = False
        with OUTPUT.open("a", encoding="utf-8") as f:  # 자동 실행 땐 화면이 없으니 파일에도 남김
            f.write(f"[{now:%Y-%m-%d %H:%M}] {note}\n\n")

    if sys.stdout is not None:
        print(text)
        print(note)
    sys.exit(0 if ok else 1)  # 실패 시 작업 스케줄러에 '실패'로 표시됨


if __name__ == "__main__":
    main()
