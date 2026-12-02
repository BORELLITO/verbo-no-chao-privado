"""Regression checks for workflow persistence without a remote or credentials."""
import os
from pathlib import Path
import subprocess

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "vnc_persist_main.sh"


@pytest.mark.parametrize(
    ("pull_status", "push_before_success", "status", "pulls", "pushes", "sleeps"),
    [(0, 0, 0, 1, 1, 0), (0, 2, 0, 3, 3, 2), (0, 4, 1, 4, 4, 3), (1, 0, 1, 4, 0, 3)],
)
def test_persistence_requires_confirmed_push(tmp_path, pull_status, push_before_success,
                                             status, pulls, pushes, sleeps):
    trace = tmp_path / "trace"
    git = tmp_path / "git"
    git.write_text(
        '#!/usr/bin/env bash\n'
        'echo "$*" >> "$TRACE"\n'
        'if [ "$1" = pull ]; then exit "$PULL_STATUS"; fi\n'
        'if [ "$1" = push ]; then\n'
        '  count=$(grep -c "^push " "$TRACE")\n'
        '  [ "$count" -gt "$PUSH_BEFORE_SUCCESS" ]\n'
        '  exit $?\n'
        'fi\n'
        'exit 9\n',
        encoding="utf8",
    )
    sleep = tmp_path / "sleep"
    sleep.write_text('#!/usr/bin/env bash\necho "sleep $*" >> "$TRACE"\n', encoding="utf8")
    for fake in (git, sleep):
        fake.chmod(0o755)

    env = dict(os.environ, PATH=f"{tmp_path}{os.pathsep}{os.environ['PATH']}", TRACE=str(trace),
               PULL_STATUS=str(pull_status), PUSH_BEFORE_SUCCESS=str(push_before_success))
    run = subprocess.run(["bash", str(SCRIPT)], env=env, cwd=tmp_path,
                         capture_output=True, text=True, timeout=10)
    calls = trace.read_text(encoding="utf8").splitlines()
    assert run.returncode == status
    assert calls.count("pull -q --rebase origin main") == pulls
    assert calls.count("push -q origin HEAD:main") == pushes
    assert calls.count("sleep 5") == sleeps
    assert ("VNC_PERSISTENCIA_OK" in run.stdout) == (status == 0)
    assert ("VNC_PERSISTENCIA_FALHOU:" in run.stderr) == (status != 0)


def test_existing_writers_invoke_persistence_as_required_step():
    for name, expected in (("curate", 2), ("ingest-voice", 1), ("voice", 1)):
        path = ROOT / ".github" / "workflows" / f"vnc-{name}.yml"
        workflow = yaml.load(path.read_text(encoding="utf8"), Loader=yaml.BaseLoader)
        matches = []
        for job in workflow["jobs"].values():
            for step in job.get("steps", []):
                run = step.get("run", "")
                assert "git push" not in run, f"{name}: use the checked persistence script"
                if "bash tools/vnc_persist_main.sh" in run:
                    matches.append(step)
                    assert "||" not in next(line for line in run.splitlines() if "vnc_persist_main.sh" in line)
                    assert job.get("continue-on-error", "false") == "false"
                    assert step.get("continue-on-error", "false") == "false"
        assert len(matches) == expected, name
