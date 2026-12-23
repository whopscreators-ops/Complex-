#!/usr/bin/env python3
"""Set the Complex app label and unique Android application ID."""
from pathlib import Path
import re
import sys

if len(sys.argv) != 2:
    raise SystemExit("Usage: rename_app.py <upstream-repository-directory>")

base = Path(sys.argv[1])
strings = base / "app/src/main/res/values/strings.xml"
gradle = base / "app/build.gradle.kts"
if not strings.is_file():
    raise SystemExit(f"Cannot find expected Android strings file: {strings}")
if not gradle.is_file():
    raise SystemExit(f"Cannot find expected Android Gradle file: {gradle}")

content = strings.read_text(encoding="utf-8")
gradle_content = gradle.read_text(encoding="utf-8")


def replace_string(name: str, value: str, source: str) -> str:
    pattern = rf'(<string\s+name="{re.escape(name)}"[^>]*>)(.*?)(</string>)'
    updated, count = re.subn(
        pattern,
        lambda match: match.group(1) + value + match.group(3),
        source,
        count=1,
        flags=re.DOTALL,
    )
    if count != 1:
        raise SystemExit(f"Could not safely locate exactly one string resource: {name}")
    return updated


application_id, count = re.subn(
    r"(?m)^(\s*applicationId\s*=\s*).+$",
    r'\1"com.whopscreators.complex"',
    gradle_content,
)
if count != 1:
    raise SystemExit("Could not safely locate exactly one applicationId declaration")

content = replace_string("app_name", "Complex", content)
content = replace_string("widget_name", "Complex Player", content)
strings.write_text(content, encoding="utf-8")
gradle.write_text(application_id, encoding="utf-8")
print("Updated Complex app label, widget name, and application ID.")
