#!/usr/bin/env python3
"""Read saved PrimerTour workspace capabilities, with an optional installed-build check."""

import argparse
import json
from pathlib import Path
import re
import shlex
import subprocess


PACKAGE = 'com.pico.spatial.primertour'
DEFAULT_PROFILE = Path(__file__).resolve().parents[1] / 'assets' / 'workspace-capabilities.json'


def run_cli(*arguments):
    result = subprocess.run(
        ['pico-cli', *arguments], capture_output=True, text=True, timeout=45, check=False,
    )
    if result.returncode:
        raise ValueError((result.stderr.strip() or result.stdout.strip() or 'pico-cli failed').splitlines()[0])
    return result.stdout


def installed_build(device):
    info = json.loads(run_cli('app', 'info', PACKAGE, '--device', device, '--format', 'json'))
    if info.get('tool_status') != 'SUCCESS':
        raise ValueError(info.get('summary', 'PrimerTour package info unavailable'))
    data = info['data']
    paths = data.get('apkPaths') or []
    build = {
        'device': data['deviceId'], 'package': data['packageName'],
        'versionName': data['versionName'], 'versionCode': str(data['versionCode']),
        'apkSha256': None,
    }
    if len(paths) != 1 or not paths[0].endswith('.apk'):
        return build, 'The profile requires a single installed APK; this package does not expose one.'
    try:
        output = run_cli('shell', '--device', device, 'sha256sum', shlex.quote(paths[0]))
    except (ValueError, OSError, subprocess.TimeoutExpired) as error:
        return build, f'Cannot fingerprint the installed APK: {error}'
    digest = re.search(r'^([0-9a-f]{64})(?=\s)', output, re.MULTILINE)
    if digest is None:
        return build, 'The device did not return an APK SHA-256 fingerprint.'
    build['apkSha256'] = digest.group(1)
    return build, None


def report(profile, device, requested):
    reference = profile['build']
    result = {'status': 'reference', 'referenceBuild': reference}
    if device:
        build, unavailable = installed_build(device)
        result['installedBuild'] = build
        if unavailable or any(build.get(key) != value for key, value in reference.items()):
            return {
                'status': 'unverified', 'installedBuild': build, 'referenceBuild': reference,
                'reason': unavailable or 'No capability profile matches this installed APK. A matching version name alone does not identify its workspace support.',
            }
        result['status'] = 'verified'

    items = profile['items']
    unknown = sorted(set(requested) - items.keys())
    if unknown:
        raise ValueError('Unknown asset ID(s) in this profile: ' + ', '.join(unknown))
    result['workspace'] = profile['workspace']
    result['items'] = {asset: items[asset] for asset in requested} if requested else items
    result['provenance'] = profile['provenance']
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group()
    target.add_argument('--device', help='PICO target ID from pico-cli device list')
    target.add_argument('--reference', action='store_true', help='Use the saved profile without checking a device (default)')
    parser.add_argument('--asset', action='append', default=[], help='Return the given asset ID; repeat to select multiple assets')
    parser.add_argument('--profile', type=Path, default=DEFAULT_PROFILE, help='Capability profile for another released build')
    options = parser.parse_args()
    try:
        profile = json.loads(options.profile.read_text(encoding='utf-8'))
        if profile.get('profileVersion') != 1 or profile['build']['package'] != PACKAGE:
            raise ValueError('Unsupported PrimerTour capability profile')
        output = report(profile, options.device, options.asset)
    except (KeyError, OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(json.dumps({'status': 'error', 'reason': str(error)}, ensure_ascii=False))
        return 1
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
