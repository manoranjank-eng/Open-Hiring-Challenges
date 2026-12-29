"""
CircuitAvishkar 2.0 — Basic computer, OS and file-navigation observation.
Run: python system_and_files_check.py
Uses only Python's standard library and does not change system settings.
"""

import platform
from pathlib import Path

print("Operating system:", platform.system())
print("OS release:", platform.release())
print("Python version:", platform.python_version())
print("Current working directory:", Path.cwd())
print("\nFiles in the current directory:")
for item in sorted(Path.cwd().iterdir()):
    kind = "Directory" if item.is_dir() else "File"
    print(f"- {item.name} ({kind})")

print("\nReflection:")
print("1. Which operating system are you using?")
print("2. What is the difference between a file and a directory?")
print("3. Why should you avoid running unknown downloaded scripts?")
