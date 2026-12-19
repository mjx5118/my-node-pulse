import base64
import json
import re
import socket
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

SOURCES_FILE = Path("sources.txt")
TIMEOUT_SEC = 0.8          # 超过 800ms 或连接失败即自动移除
MAX_WORKERS = 20
SCHEME_RE = re.compile(r"^(vless|vmess|trojan|ss|ssr|hysteria2|hy2|tuic)://", re.I)


def load_sources() -> list[str]:
    if not SOURCES_FILE.exists():
        print("[WARN] 未找到 sources.txt")
        return []
    urls = []
    for line in SOURCES_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and line.startswith("https://"):
            urls.append(line)
    return urls


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "NodePulse-Bot/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", errors="ignore").strip()


def decode_b64(text: str) -> str:
    clean = text.replace("\n", "").replace("\r", "").replace("-", "+").replace("_", "/")
    padded = clean + "=" * (-len(clean) % 4)
    return base64.b64decode(padded).decode("utf-8", errors="ignore")


def decode_if_base64(text: str) -> str:
    if SCHEME_RE.search(text):
        return text
    try:
        decoded = decode_b64(text)
        if SCHEME_RE.search(decoded):
            return decoded
    except Exception:
        pass
    return text


def extract_host_port(link: str):
    if link.lower().startswith("vmess://"):
        data = json.loads(decode_b64(link[8:].strip()))
        return data.get("add"), int(data.get("port", 443))

    base = link.split("#", 1)[0]
    if base.lower().startswith("ss://") and "@" not in base:
        decoded = decode_b64(base[5:].split("?", 1)[0])
        if "@" in decoded:
            host_port = decoded.rsplit("@", 1)[1]
            if host_port.startswith("["):
                m = re.match(r"^\[([^\]]+)\]:(\d+)$", host_port)
                if m:
                    return m.group(1), int(m.group(2))
            host, _, port = host_port.rpartition(":")
            return host, int(port or 443)

    parsed = urllib.parse.urlparse(base)
    return parsed.hostname, parsed.port or 443


def check_tcp(link: str):
    try:
        host, port = extract_host_port(link)
        if not host:
            return None
        start = time.monotonic()
        with socket.create_connection((host, port), timeout=TIMEOUT_SEC):
            ms = int((time.monotonic() - start) * 1000)
            return (ms, link)
    except Exception:
        return None


def main():
    sources = load_sources()
    raw_links = set()

    for url in sources:
        try:
            body = decode_if_base64(fetch_text(url))
            for line in body.splitlines():
                line = line.strip()
                if SCHEME_RE.match(line):
                    raw_links.add(line)
        except Exception as exc:
            print(f"[WARN] 拉取失败 {url}: {exc}")

    alive = []
    if raw_links:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            for res in pool.map(check_tcp, raw_links):
                if res:
                    alive.append(res)

    alive.sort(key=lambda x: x[0])
    lines = [link for _, link in alive]
    plain = "\n".join(lines) + ("\n" if lines else "")

    Path("nodes.txt").write_text(plain, encoding="utf-8")
    Path("sub_base64.txt").write_text(
        base64.b64encode(plain.encode("utf-8")).decode("ascii"),
        encoding="utf-8",
    )
    Path("status.json").write_text(
        json.dumps(
            {
                "updated_at": datetime.now(timezone.utc).isoformat(),
                "sources_count": len(sources),
                "total_fetched": len(raw_links),
                "alive_count": len(lines),
                "removed_count": len(raw_links) - len(lines),
                "timeout_ms": int(TIMEOUT_SEC * 1000),
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"完成：抓取 {len(raw_links)}，存活 {len(lines)}，移除 {len(raw_links) - len(lines)}")


if __name__ == "__main__":
    main()
