#!/usr/bin/env python3
"""Open a local workspace document in PrimerTour through the selected PICO device."""
import argparse
import base64
import json
from pathlib import Path
import re
import subprocess
import tempfile

MAX_BYTES = 48 * 1024
PACKAGE = "com.pico.spatial.primertour"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--device", required=True, help="PICO target ID from pico-cli device list")
    parser.add_argument("--read-only", action="store_true", help="Show Replay and Quit controls")
    args = parser.parse_args()

    try:
        with args.workspace.open("rb") as file:
            data = file.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            parser.error("workspace exceeds 48 KiB")
        document = json.loads(data.decode("utf-8-sig"))
        if not isinstance(document, dict) or type(document.get("version")) is not int or document["version"] != 1:
            parser.error("a workspace must be a JSON object with version 1")
    except (OSError, ValueError) as error:
        parser.error(str(error))

    payload = base64.b64encode(data).decode("ascii")
    mode = " --ez workspace_editable false" if args.read_only else ""
    command = (
        f"am start -W -n {PACKAGE}/.platform.LaunchActivity "
        f"-a {PACKAGE}.action.PLAY_WORKSPACE --es workspace_json_base64 {payload}{mode}\n"
    )
    try:
        with tempfile.TemporaryDirectory(prefix="primer-workspace-") as directory:
            script = Path(directory) / "play.sh"
            script.write_text(command, encoding="utf-8")
            result = subprocess.run(
                ["pico-cli", "shell", "--device", args.device, "--command-file", str(script)],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, check=False,
            )
    except OSError as error:
        parser.exit(1, f"{error}\n")
    print(result.stdout, end="")
    if result.returncode or re.search(r"^\s*(Error(?: type \d+)?:?|Exception)\b", result.stdout, re.MULTILINE):
        parser.exit(1, "PrimerTour did not accept the Android launch command.\n")


if __name__ == "__main__":
    main()
