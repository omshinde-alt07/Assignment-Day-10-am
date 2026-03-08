from collections import Counter, defaultdict
from typing import List, Dict, Any

logs: List[str] = [
    "2026-03-08 10:00:01 | INFO | server | Server started",
    "2026-03-08 10:05:11 | WARNING | auth | Password attempt failed",
    "2026-03-08 10:10:21 | ERROR | database | Connection timeout",
    "2026-03-08 10:15:31 | INFO | server | Health check passed",
    "2026-03-08 10:20:41 | ERROR | auth | Invalid login attempt",
    "2026-03-08 10:25:51 | ERROR | database | Query failed",
    "2026-03-08 10:30:10 | CRITICAL | payment | Payment gateway down",
    "2026-03-08 10:35:22 | ERROR | auth | Invalid login attempt",
    "2026-03-08 10:40:33 | WARNING | server | High memory usage",
    "2026-03-08 10:45:44 | INFO | payment | Payment processed",
]

def parse_log(line: str) -> Dict[str, str]:
    """
    Parse a log line into a dictionary.

    Format:
    timestamp | level | module | message
    """

    parts = [p.strip() for p in line.split("|")]

    if len(parts) != 4:
        return {}

    return {
        "timestamp": parts[0],
        "level": parts[1],
        "module": parts[2],
        "message": parts[3]
    }


def parse_logs(log_lines: List[str]) -> List[Dict[str, str]]:
    """
    Convert raw log strings into structured dictionaries.
    """

    return [parse_log(line) for line in log_lines if parse_log(line)]


def analyze_logs(parsed_logs: List[Dict[str, str]]) -> Dict[str, Any]:
    """
    Analyze logs using Counter and defaultdict.
    """

    if not parsed_logs:
        return {}

    level_counter = Counter()
    module_counter = Counter()
    error_messages = Counter()
    errors_by_module = defaultdict(list)

    for entry in parsed_logs:

        level = entry.get("level")
        module = entry.get("module")
        message = entry.get("message")

        level_counter[level] += 1
        module_counter[module] += 1

        if level == "ERROR":
            error_messages[message] += 1
            errors_by_module[module].append(message)

    total_entries = len(parsed_logs)
    error_count = level_counter.get("ERROR", 0)

    summary = {
        "total_entries": total_entries,
        "error_rate": round((error_count / total_entries) * 100, 2),
        "level_distribution": dict(level_counter),
        "most_active_modules": module_counter.most_common(3),
        "top_errors": error_messages.most_common(3),
        "busiest_module": module_counter.most_common(1)[0][0],
        "errors_by_module": dict(errors_by_module)
    }

    return summary