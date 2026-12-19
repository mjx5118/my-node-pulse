import base64
import json
import re
import socket
import time
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = "mjx5118/my-node-pulse"
PAGES_URL = "https://mjx5118.github.io/my-node-pulse/"
RAW_BASE = f"https://raw.githubusercontent.com/{REPO}/main"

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


def get_protocol(link: str) -> str:
    m = SCHEME_RE.match(link)
    if not m:
        return "OTHER"
    p = m.group(1).upper()
    return "HYSTERIA2" if p == "HY2" else p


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
            return (ms, host, port, get_protocol(link), link)
    except Exception:
        return None


def write_readme(sources_count: int, total_fetched: int, alive: list, updated_utc: datetime):
    local_time = (updated_utc + timedelta(hours=8)).strftime("%Y-%m-%d %H:%M:%S (UTC+8)")
    alive_count = len(alive)
    removed_count = total_fetched - alive_count
    avg_ms = int(sum(x[0] for x in alive) / alive_count) if alive_count else 0

    proto_counts = Counter(x[3] for x in alive)
    proto_rows = [f"| `{proto}` | {count} |" for proto, count in proto_counts.most_common()]
    if not proto_rows:
        proto_rows = ["| 暂无 | 0 |"]

    top_rows = [
        f"| {idx} | `{proto}` | `{host}:{port}` | **{ms} ms** |"
        for idx, (ms, host, port, proto, _) in enumerate(alive[:15], 1)
    ]
    if not top_rows:
        top_rows = ["| - | - | 暂无存活节点 | - |"]

    top_links = [x[4] for x in alive[:15]]
    fence = "`" * 3

    lines = [
        "# NodePulse",
        "",
        "> GitHub 节点自动聚合、延迟检测与失效服务器自动清理工作台（每日 03:00 自动更新）",
        "",
        "## 快速入口",
        "",
        f"- **交互管理网页**：[{PAGES_URL}]({PAGES_URL})",
        f"- **Base64 订阅链接（推荐导入客户端）**：`{RAW_BASE}/sub_base64.txt`",
        f"- **纯文本节点列表**：`{RAW_BASE}/nodes.txt`",
        f"- **状态 JSON**：`{RAW_BASE}/status.json`",
        "",
        "## 最新状态",
        "",
        "| 指标 | 数值 |",
        "| :--- | :--- |",
        f"| 最后更新时间 | `{local_time}` |",
        f"| 启用订阅源数 | {sources_count} |",
        f"| 总抓取节点数 | {total_fetched} |",
        f"| 存活可用节点 | **{alive_count}** |",
        f"| 已自动移除失效 | {removed_count} |",
        f"| 平均 TCP 延迟 | {avg_ms} ms（阈值 `{int(TIMEOUT_SEC * 1000)} ms`） |",
        "",
        "## 协议分布",
        "",
        "| 协议 | 存活数量 |",
        "| :--- | :--- |",
        *proto_rows,
        "",
        "## 延迟最低 Top 15",
        "",
        "| # | 协议 | 服务器地址 | TCP 延迟 |",
        "| :--- | :--- | :--- | :--- |",
        *top_rows,
        "",
        "<details>",
        "<summary>展开复制 Top 15 节点链接</summary>",
        "",
        f"{fence}text",
        *top_links,
        fence,
        "",
        "</details>",
        "",
    ]
    Path("README.md").write_text("\n".join(lines), encoding="utf-8")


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
    node_lines = [x[4] for x in alive]
    plain = "\n".join(node_lines) + ("\n" if node_lines else "")
    now_utc = datetime.now(timezone.utc)

    Path("nodes.txt").write_text(plain, encoding="utf-8")
    Path("sub_base64.txt").write_text(
        base64.b64encode(plain.encode("utf-8")).decode("ascii"),
        encoding="utf-8",
    )
    Path("status.json").write_text(
        json.dumps(
            {
                "updated_at": now_utc.isoformat(),
                "sources_count": len(sources),
                "total_fetched": len(raw_links),
                "alive_count": len(node_lines),
                "removed_count": len(raw_links) - len(node_lines),
                "timeout_ms": int(TIMEOUT_SEC * 1000),
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    write_readme(len(sources), len(raw_links), alive, now_utc)
    print(f"完成：抓取 {len(raw_links)}，存活 {len(node_lines)}，移除 {len(raw_links) - len(node_lines)}")


if __name__ == "__main__":
    main()


