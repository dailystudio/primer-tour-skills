#!/usr/bin/env python3
"""Package a Primer workspace JSON in a standalone launcher APK."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile

MAX_BYTES = 48 * 1024
SKILL_ROOT = Path(__file__).resolve().parents[1]
BUNDLED_TEMPLATE = SKILL_ROOT / "assets" / "workspace-launcher"
TEMPLATE = BUNDLED_TEMPLATE if BUNDLED_TEMPLATE.is_dir() else (
    SKILL_ROOT / "../../../primertour/workspace-launcher"
).resolve()


def read_document(path):
    with path.open("rb") as source:
        data = source.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("workspace exceeds 48 KiB")
    document = json.loads(data.decode("utf-8-sig"))
    if not isinstance(document, dict) or type(document.get("version")) is not int or document["version"] != 1:
        raise ValueError("workspace must be a JSON object with version 1")
    if not isinstance(document.get("objects"), list) or not 1 <= len(document["objects"]) <= 24:
        raise ValueError("workspace must have an objects array with 1–24 entries")
    return data


def build(template, data, output, properties, offline):
    with tempfile.TemporaryDirectory(prefix="primer-workspace-project-") as directory:
        project = Path(directory)
        for name in ("build.gradle.kts", "settings.gradle.kts"):
            shutil.copyfile(template / name, project / name)
        for name in ("gradle", "src"):
            shutil.copytree(template / name, project / name)
        (project / "workspace.json").write_bytes(data)

        java_home = os.environ.get("JAVA_HOME")
        java = str(Path(java_home) / "bin" / ("java.exe" if os.name == "nt" else "java")) if java_home else "java"
        command = [
            java, "-classpath", str(project / "gradle" / "wrapper" / "gradle-wrapper.jar"),
            "org.gradle.wrapper.GradleWrapperMain", "assembleDebug",
        ]
        if offline:
            command.append("--offline")
        command.extend(f"-P{name}={value}" for name, value in properties.items() if value is not None)
        subprocess.run(command, cwd=project, check=True)

        apk = project / "build" / "outputs" / "apk" / "debug" / "workspace-launcher-debug.apk"
        with zipfile.ZipFile(apk) as archive:
            if archive.read("assets/workspace.json") != data:
                raise ValueError("the APK does not contain the requested workspace JSON")
        output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".primer-workspace-", dir=output.parent) as staging:
            staged_apk = Path(staging) / output.name
            shutil.copyfile(apk, staged_apk)
            staged_apk.replace(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--output", type=Path, required=True, help="Destination APK path")
    parser.add_argument("--editable", action="store_true", help="Enable Back to Build")
    parser.add_argument("--application-id", help="Package ID for a separately installable launcher")
    parser.add_argument("--app-name", help="Label shown on the installed launcher")
    parser.add_argument("--maven-mirror", help="Optional Maven repository ahead of the default repositories")
    parser.add_argument("--offline", action="store_true", help="Use Gradle's cached dependencies")
    args = parser.parse_args()

    output = args.output.absolute()
    if output.suffix.lower() != ".apk":
        parser.error("--output must name an .apk file")

    properties = {
        "primerWorkspaceEditable": str(args.editable).lower(),
        "primerWorkspaceApplicationId": args.application_id,
        "primerWorkspaceName": args.app_name,
        "primerGradleMirror": args.maven_mirror,
    }
    try:
        data = read_document(args.workspace)
        build(TEMPLATE, data, output, properties, args.offline)
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Gradle build failed with exit status {error.returncode}.\n")
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        parser.exit(1, f"{error}\n")
    print(output)


if __name__ == "__main__":
    main()
