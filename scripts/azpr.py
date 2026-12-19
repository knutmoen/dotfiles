#!/usr/bin/env python3
"""Opprett eller lukk en Azure Repos-PR for branchen som er sjekket ut."""
import json
import subprocess
import sys
from urllib.parse import quote, unquote, urlsplit


def run(*args, capture=False):
    result = subprocess.run(args, check=True, text=True, capture_output=capture)
    return result.stdout if capture else result.returncode


def context():
    branch = run('git', 'symbolic-ref', '--quiet', '--short', 'HEAD', capture=True).strip()
    remote = run('git', 'remote', 'get-url', 'origin', capture=True).strip()
    if remote.startswith('git@ssh.dev.azure.com:v3/'):
        parts = remote.split(':v3/', 1)[1].split('/')
    elif remote.startswith('ssh://git@ssh.dev.azure.com/v3/'):
        parts = urlsplit(remote).path.removeprefix('/v3/').split('/')
    else:
        url = urlsplit(remote)
        parts = url.path.strip('/').split('/')
        if url.hostname == 'dev.azure.com' and len(parts) == 4 and parts[2] == '_git':
            parts = [parts[0], parts[1], parts[3]]
        elif url.hostname and url.hostname.endswith('.visualstudio.com') and len(parts) == 3 and parts[1] == '_git':
            parts = [url.hostname.split('.')[0], parts[0], parts[2]]
        else:
            parts = []
    if len(parts) != 3 or not all(parts):
        raise ValueError('origin må være en Azure Repos-URL (HTTPS eller SSH).')
    org, project, repo = map(unquote, parts)
    return branch, 'https://dev.azure.com/' + quote(org, safe=''), project, repo


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help', 'help'):
        print('Bruk: azpr.py create [az repos pr create-valg] | abandon')
        return 0
    action, extra = sys.argv[1], sys.argv[2:]
    if action not in ('create', 'abandon') or (action == 'abandon' and extra):
        raise ValueError('Bruk: azpr.py create [valg] | abandon')
    branch, org, project, repo = context()
    scope = ['--organization', org, '--project', project, '--repository', repo, '--detect', 'false']
    if action == 'create':
        run('az', 'repos', 'pr', 'create', *scope, '--source-branch', branch, *extra)
        return 0
    data = run('az', 'repos', 'pr', 'list', *scope, '--source-branch', branch,
               '--status', 'active', '--top', '2', '--output', 'json', capture=True)
    prs = json.loads(data)
    if len(prs) != 1:
        raise ValueError(f'Fant {len(prs) if len(prs) < 2 else "minst 2"} aktive PR-er for {branch!r} i {repo!r}. Velg PR manuelt i Azure DevOps.')
    pr = prs[0]
    print(f'Lukker PR #{pr["pullRequestId"]}: {pr["title"]} ({pr["sourceRefName"]} → {pr["targetRefName"]})', flush=True)
    run('az', 'repos', 'pr', 'update', '--organization', org, '--detect', 'false',
        '--id', str(pr['pullRequestId']), '--status', 'abandoned')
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
