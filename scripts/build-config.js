// .env.local(로컬) 또는 환경변수(Vercel) → portfolio/config.js 생성
// 실행: node scripts/build-config.js   (추가 설치 없음)
const fs = require("fs");
const path = require("path");

const root = path.join(__dirname, "..");
const envFile = path.join(root, ".env.local");

// 1) .env.local이 있으면 읽기 (Vercel에는 없음 → 환경변수 사용)
const env = {};
if (fs.existsSync(envFile)) {
  for (const line of fs.readFileSync(envFile, "utf8").split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
    if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
  }
}
const url = process.env.SUPABASE_URL || env.SUPABASE_URL;
const key = process.env.SUPABASE_ANON_KEY || env.SUPABASE_ANON_KEY;

if (!url || !key) {
  console.error("SUPABASE_URL 또는 SUPABASE_ANON_KEY가 없습니다 (.env.local 또는 환경변수 확인)");
  process.exit(1);
}

// 2) 안전장치: 관리자 키(service_role / secret)면 중단
function keyRole(k) {
  if (k.startsWith("sb_secret_")) return "secret";
  if (k.startsWith("sb_publishable_")) return "anon";
  try {
    return JSON.parse(Buffer.from(k.split(".")[1], "base64url").toString()).role;
  } catch (e) {
    return "unknown";
  }
}
const role = keyRole(key);
if (role !== "anon") {
  console.error("🚨 공개용(anon) 키가 아닙니다 (role: " + role + "). config.js를 만들지 않았습니다.");
  process.exit(1);
}

// 3) config.js 쓰기
const out = path.join(root, "portfolio", "config.js");
fs.writeFileSync(
  out,
  "// 자동 생성 파일 — 직접 고치지 마세요 (scripts/build-config.js)\n" +
    "window.SUPABASE_CONFIG = " + JSON.stringify({ url, anonKey: key }) + ";\n"
);
console.log("portfolio/config.js 생성 완료 (키: " + key.slice(0, 8) + "***)");
