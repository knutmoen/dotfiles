#!/usr/bin/env python3
"""Vis Azure Pipelines-builder for en branch i gjeldende Azure Repos-repo."""
import argparse
import json
import subprocess
import sys

from azpr import context, run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('branch', nargs='?', help='Branchnavn (standard: gjeldende branch)')
    args = parser.parse_args()
    current_branch, org, project, repo = context()
    branch = args.branch or current_branch
    ref = branch if branch.startswith('refs/heads/') else 'refs/heads/' + branch
    data = run('az', 'pipelines', 'build', 'list', '--organization', org,
               '--project', project, '--detect', 'false', '--branch', ref,
               '--output', 'json', capture=True)
    builds = [build for build in json.loads(data)
              if (build.get('repository') or {}).get('name', '').casefold() == repo.casefold()]
    builds.sort(key=lambda build: build.get('queueTime') or '', reverse=True)
    print(f'Build-status for {repo}: {branch}')
    if not builds:
        print('Fant ingen builder for denne branchen i repoet.')
        return 0
    print(f'{"ID":<10} {"PIPELINE":<35} {"STATUS":<15} {"RESULTAT":<20} {"COMMIT":<12} KØTID (UTC)')
    for build in builds[:10]:
        print(f'{str(build.get("id", "")):<10} '
              f'{(build.get("definition") or {}).get("name", ""):<35} '
              f'{(build.get("status") or "-"):<15} '
              f'{(build.get("result") or "-"):<20} '
              f'{(build.get("sourceVersion") or "-")[:12]:<12} '
              f'{build.get("queueTime") or "-"}')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as exc:
        if exc.stderr:
            print(exc.stderr.strip(), file=sys.stderr)
        print(f'Kommandoen feilet (exit {exc.returncode}).', file=sys.stderr)
        sys.exit(exc.returncode or 1)
    except (ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(f'Feil: {exc}', file=sys.stderr)
        sys.exit(1)
