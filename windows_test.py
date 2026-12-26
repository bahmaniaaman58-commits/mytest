"""Basic Python and temporary-file test for the Windows project test workflow."""

import platform
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    print(f"System: {platform.system()} {platform.release()}")
    print(f"Python: {platform.python_version()}")
    with TemporaryDirectory() as folder:
        path = Path(folder) / "test file.txt"
        message = "Hello from Python!"
        path.write_text(message, encoding="utf-8")
        if path.read_text(encoding="utf-8") != message:
            raise SystemExit("Failed: file contents changed.")
    print("Passed: Python created, read and removed a temporary file.")


if __name__ == "__main__":
    main()
