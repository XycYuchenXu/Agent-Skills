
#!/usr/bin/env python3
"""开源前扫描：只读，不修改任何文件。

检查项：
  BLOCK 专有许可的技能 / 个人信息（家目录路径）/ 疑似密钥 / 误入库的生成物
  WARN  不可商用或 SA 技能 / 收敛性许可缺失 / 提交者邮箱 / 大文件
  INFO  统计信息

用法：
  python3 scripts/prepublish_scan.py           # 报告
  python3 scripts/prepublish_scan.py --check   # 有 BLOCK 时 exit 1
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)

HOME_PATH_RE = re.compile(r"/Users/([A-Za-z0-9._-]+)/")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
SECRET_RES = [
    ("openai/anthropic key", re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}")),
    ("github token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}")),
    ("aws access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private key block", re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----")),
]
EMAIL_ALLOW = {
    "name@example.com", "firstAuthor@affiliation1.com", "secondAuthor@affilation2.com",
    "thirdAuthor@affiliation1.com", "email@affiliation.com", "proceedings-questions@aaai.org",
    "support@softconf.com",
}
TEXT_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".py", ".sh", ".js", ".mjs", ".ts",
            ".tex", ".sty", ".bst", ".cfg", ".toml", ".cff", ".example", ".csv", ".html",
            ".ps1", ".do", ".lua", ".bib", ".mplstyle"}

blockers = []
warnings = []
infos = []


def tracked_files():
    try:
        out = subprocess.check_output(["git", "-C", BASE, "ls-files", "-z"], stderr=subprocess.DEVNULL)
        return [p for p in out.decode("utf-8", "ignore").split("\0") if p]
    except Exception:
        files = []
        for root, dirs, names in os.walk(BASE):
            dirs[:] = [d for d in dirs if d not in (".git", "all_skills", "backups")]
            for n in names:
                files.append(os.path.relpath(os.path.join(root, n), BASE))
        return files


def read(path):
    with open(os.path.join(BASE, path), encoding="utf-8", errors="ignore") as f:
        return f.read()


def scan_licenses():
    try:
        sys.path.insert(0, HERE)
        import audit
        rows = audit.collect()
    except Exception as exc:
        warnings.append("无法运行 audit：%s" % exc)
        return
    blocked = [r for r in rows if r["redistribution"] == "blocked"]
    restricted = [r for r in rows if r["redistribution"] == "restricted"]
    unknown = [r for r in rows if r["redistribution"] == "needs-review"]
    if blocked:
        blockers.append("专有许可技能 %d 个（无再分发授权）：%s" % (
            len(blocked), ", ".join(r["name"] for r in blocked)))
    if restricted:
        warnings.append("不可商用/SA 技能 %d 个（可公开但须标注）：%s" % (
            len(restricted), ", ".join(r["name"] for r in restricted)))
    if unknown:
        warnings.append("许可不明技能 %d 个：%s" % (len(unknown), ", ".join(r["name"] for r in unknown)))


def scan_files(files):
    personal_paths, emails, secrets, big = [], [], [], []
    for rel in files:
        ext = os.path.splitext(rel)[1].lower()
        if ext == ".pdf":
            continue
        full = os.path.join(BASE, rel)
        try:
            if os.path.getsize(full) > 1024 * 1024:
                big.append((rel, os.path.getsize(full)))
        except OSError:
            continue
        if ext not in TEXT_EXT and not rel.endswith("LICENSE") and "LICENSE" not in os.path.basename(rel):
            continue
        try:
            lines = read(rel).splitlines()
        except OSError:
            continue
        for i, line in enumerate(lines, 1):
            low = line.lower()
            for m in HOME_PATH_RE.finditer(line):
                user = m.group(1)
                if user.lower() in ("yourname", "example", "username"):
                    continue
                personal_paths.append((rel, i, user))
            if "re.compile" in low or "regex" in low:
                continue
            for m in EMAIL_RE.finditer(line):
                addr = m.group(0)
                if addr in EMAIL_ALLOW or addr.endswith(".example") or "example" in addr:
                    continue
                emails.append((rel, i, addr))
            for label, rx in SECRET_RES:
                if rx.search(line):
                    secrets.append((rel, i, label))
    if personal_paths:
        names = sorted({u for _, _, u in personal_paths})
        blockers.append("文件里出现个人家目录路径 %d 处（用户：%s），示例：%s" % (
            len(personal_paths), ", ".join(names), personal_paths[0][0]))
    if secrets:
        blockers.append("疑似密钥 %d 处：%s" % (len(secrets), secrets[0][0]))
    if emails:
        uniq = sorted({e for _, _, e in emails})
        warnings.append("文件中的邮箱 %d 处 / %d 个（多为上游模板联系人，需人工确认）：%s" % (
            len(emails), len(uniq), ", ".join(uniq[:6])))
    if big:
        infos.append("大于 1 MB 的文件 %d 个，最大：%s (%.1f MB)" % (
            len(big), big[0][0], big[0][1] / 1048576))


def scan_history():
    try:
        pad = subprocess.check_output(["git", "-C", BASE, "log", "--format=%ae"], stderr=subprocess.DEVNULL)
        emails = sorted({e for e in pad.decode().split() if e})
        if emails:
            warnings.append("git 历史的提交者邮箱：%s（公开后永久可见，可用 noreply 地址重写）" % ", ".join(emails))
        n = subprocess.check_output(["git", "-C", BASE, "rev-list", "--count", "HEAD"],
                                    stderr=subprocess.DEVNULL).decode().strip()
        infos.append("git 历史：%s 个提交" % n)
    except Exception:
        pass


def scan_generated():
    files = tracked_files()
    bad = [f for f in files if f.startswith(("all_skills/", "backups/", ".system/"))]
    if bad:
        blockers.append("生成物被纳入版本控制：%s" % ", ".join(bad[:3]))
    if "docs/SKILLS_INDEX.md" in files:
        infos.append("docs/SKILLS_INDEX.md 已入库（便于 GitHub 浏览，CI 校验新鲜度）")
    else:
        warnings.append("docs/SKILLS_INDEX.md 未入库：GitHub 上无法直接浏览索引")


def main():
    files = tracked_files()
    infos.append("受版本控制的文件：%d 个" % len(files))
    scan_licenses()
    scan_files(files)
    scan_generated()
    scan_history()

    print("== 开源前扫描 ==")
    for label, items in (("BLOCK", blockers), ("WARN", warnings), ("INFO", infos)):
        print("")
        print("%s (%d)" % (label, len(items)))
        for it in items:
            print("  - " + it)
    print("")
    if blockers:
        print("结论：存在 %d 项阻塞，未达到可公开状态。" % len(blockers))
        if "--check" in sys.argv:
            sys.exit(1)
    else:
        print("结论：无阻塞项。")


if __name__ == "__main__":
    main()
