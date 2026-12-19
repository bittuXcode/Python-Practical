# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 4 - File Handling & Introduction to NumPy
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

import re
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"

SAMPLE_LOG_LINES = [
    "2026-12-18 09:00:01 INFO Application server started on port 8080",
    "2026-12-18 09:01:14 INFO Connected to primary database pool successfully",
    "2026-12-18 09:02:35 INFO User authentication service initialized",
    "2026-12-18 09:03:10 WARNING Database query latency exceeded threshold 250ms",
    "2026-12-18 09:04:22 INFO Cache warmed with 1200 session records",
    "2026-12-18 09:05:45 ERROR Failed to connect to payment gateway timeout",
    "2026-12-18 09:06:11 INFO Retrying payment gateway connection attempt 1",
    "2026-12-18 09:07:03 INFO Payment gateway connection restored successfully",
    "2026-12-18 09:08:29 WARNING Memory usage reached 78 percent on worker node",
    "2026-12-18 09:09:44 INFO Scheduled backup job started for database",
    "2026-12-18 09:10:50 ERROR Disk write timeout while flushing transaction log",
    "2026-12-18 09:11:18 WARNING Retry buffer reached 80 percent capacity",
    "2026-12-18 09:12:04 INFO Disk write recovered after automatic retry",
    "2026-12-18 09:13:27 INFO User bittu logged into admin dashboard",
    "2026-12-18 09:14:40 WARNING Slow API response detected on report endpoint",
    "2026-12-18 09:15:12 INFO Exported daily transaction report successfully",
    "2026-12-18 09:16:33 ERROR Unhandled null payload received from webhook client",
    "2026-12-18 09:17:49 INFO Webhook retry queued in background worker",
    "2026-12-18 09:18:20 WARNING High CPU usage observed during batch analytics",
    "2026-12-18 09:19:55 INFO Batch analytics completed within SLA window",
    "2026-12-18 09:20:15 ERROR Connection reset by upstream cache server",
    "2026-12-18 09:21:41 INFO Upstream cache server reconnected cleanly",
    "2026-12-18 09:22:19 INFO Health check passed across all 4 service nodes",
    "2026-12-18 09:23:05 INFO Scheduled backup job completed without errors",
]


def generate_sample_log(path: Path) -> None:
    """Write at least 20 structured log lines using 'w' mode and context manager."""
    with open(path, "w", encoding="utf-8") as fh:
        for line in SAMPLE_LOG_LINES:
            fh.write(line + "\n")


def analyze_log_file(path: Path) -> dict:
    """Read server.log using 'r' mode and compute line, word, char, severity, and top-word stats."""
    severity_counts = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})
    word_counts: Counter[str] = Counter()
    total_lines = 0
    total_words = 0
    total_chars = 0

    with open(path, "r", encoding="utf-8") as fh:
        for raw_line in fh:
            total_lines += 1
            total_chars += len(raw_line)
            stripped = raw_line.strip()
            if not stripped:
                continue

            parts = stripped.split()
            total_words += len(parts)

            if len(parts) >= 3 and parts[2] in severity_counts:
                severity_counts[parts[2]] += 1
                message_text = " ".join(parts[3:])
            else:
                message_text = stripped

            for token in re.findall(r"[A-Za-z]+", message_text.lower()):
                if len(token) >= 3:
                    word_counts[token] += 1

    return {
        "total_lines": total_lines,
        "total_words": total_words,
        "total_chars": total_chars,
        "severity_counts": dict(severity_counts),
        "top_5_words": word_counts.most_common(5),
    }


def write_summary_report(report_path: Path, stats: dict) -> None:
    """Write formatted analysis summary to report.txt using 'w' mode."""
    lines = [
        "====================================================",
        "          SERVER LOG ANALYSIS REPORT",
        "====================================================",
        f"Source Log File   : {LOG_FILE.name}",
        f"Generated At      : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total Lines       : {stats['total_lines']}",
        f"Total Words       : {stats['total_words']}",
        f"Total Characters  : {stats['total_chars']}",
        "",
        "Severity Breakdown:",
        f"  - INFO          : {stats['severity_counts']['INFO']}",
        f"  - WARNING       : {stats['severity_counts']['WARNING']}",
        f"  - ERROR         : {stats['severity_counts']['ERROR']}",
        "",
        "Top 5 Most Frequent Message Words:",
    ]
    for rank, (word, freq) in enumerate(stats["top_5_words"], start=1):
        lines.append(f"  {rank}. {word:<15} -> {freq} occurrence(s)")
    lines.append("====================================================")

    content = "\n".join(lines) + "\n"
    with open(report_path, "w", encoding="utf-8") as fh:
        fh.write(content)
    print(content)


def append_audit_log(audit_path: Path, stats: dict) -> None:
    """Append an execution timestamp record to audit.txt using 'a' mode."""
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"[{ts}] Analyzed {LOG_FILE.name} | lines={stats['total_lines']} "
        f"| errors={stats['severity_counts']['ERROR']} -> wrote {REPORT_FILE.name}\n"
    )
    with open(audit_path, "a", encoding="utf-8") as fh:
        fh.write(entry)


def main() -> None:
    generate_sample_log(LOG_FILE)
    stats = analyze_log_file(LOG_FILE)
    write_summary_report(REPORT_FILE, stats)
    append_audit_log(AUDIT_FILE, stats)
    print(f"Files updated: {LOG_FILE.name}, {REPORT_FILE.name}, {AUDIT_FILE.name}")


if __name__ == "__main__":
    main()
