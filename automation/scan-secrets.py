#!/usr/bin/env python3
"""Quét repo tìm bí mật trước khi đẩy. Chỉ in tên file và số dòng, không in giá trị. Có phát hiện thì dừng (exit 1)."""
import os
import re
import sys

PATTERNS = {
    "khoá Anthropic": r"sk-ant-[A-Za-z0-9_-]{10,}",
    "khoá OpenAI": r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}",
    "token GitHub": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}",
    "khoá Google": r"AIza[0-9A-Za-z_-]{30,}|ya29\.[0-9A-Za-z_-]{20,}",
    "token Telegram": r"\b\d{8,10}:[A-Za-z0-9_-]{30,}",
    "token Slack": r"xox[baprs]-[A-Za-z0-9-]{10,}",
    "khoá AWS": r"\bAKIA[0-9A-Z]{16}\b",
    "khoá riêng": r"BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY",
    "JWT": r"\beyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.",
    "chuỗi kết nối có mật khẩu": r"\b(?:postgres|postgresql|mysql|mongodb)://[^\s:/]+:[^\s@]+@",
    "gán mật khẩu": r"(?i)(?:password|passwd|mật khẩu|api[_-]?key|client_secret|secret_key)[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9!@#$%^&*_+./-]{8,}",
    "số căn cước": r"(?i)(?:CCCD|căn cước|CMND)\D{0,12}\d{9,12}",
}
PATTERNS = {label: re.compile(pattern_text) for label, pattern_text in PATTERNS.items()}
FORBIDDEN_NAME = re.compile(r"(?i)^(\.env(\..*)?|mk\.csv|\.claude\.json.*|cookies?.*|.*\.(pem|key|p12|jsonl|sqlite|mp4|mov))$")
# Tài liệu mẫu của skill browser-control có mật khẩu ví dụ, không phải bí mật thật.
SKIPPED_PREFIXES = (os.path.join("skills", "browser-control") + os.sep,)
SKIPPED_DIRECTORIES = {".git", "node_modules"}


def main(root):
    findings = []
    file_count = 0
    for directory, subdirectories, file_names in os.walk(root):
        subdirectories[:] = [name for name in subdirectories if name not in SKIPPED_DIRECTORIES]
        for file_name in file_names:
            path = os.path.join(directory, file_name)
            relative = os.path.relpath(path, root)
            if relative == os.path.join("automation", "scan-secrets.py"):
                continue
            file_count += 1
            if FORBIDDEN_NAME.match(file_name):
                findings.append((relative, 0, "tên file bị cấm"))
                continue
            if os.path.islink(path) or relative.startswith(SKIPPED_PREFIXES):
                continue
            try:
                with open(path, encoding="utf8") as file:
                    for line_number, line in enumerate(file, 1):
                        for label, pattern in PATTERNS.items():
                            if pattern.search(line):
                                findings.append((relative, line_number, label))
            except (UnicodeDecodeError, OSError):
                continue  # file nhị phân
    print(f"Đã quét {file_count} file.")
    if findings:
        print("DỪNG — nghi có bí mật:")
        for file, line_number, label in findings:
            print(f"  {file}:{line_number} — {label}")
        return 1
    print("Không phát hiện bí mật.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
