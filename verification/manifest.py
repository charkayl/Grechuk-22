"""Generate a candidate manifest from the reviewed Git index at the project root."""
import hashlib
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=root)


def main():
    if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != root:
        raise SystemExit("Run inside the release repository")
    entries = git("ls-files", "--stage", "-z").split(b"\0")
    rows = []
    for entry in entries:
        if not entry:
            continue
        spec, raw = entry.split(b"\t", 1)
        name = raw.decode("utf8")
        mode, oid, stage = spec.split()
        if stage != b"0" or mode not in (b"100644", b"100755") or any(c in name for c in "\r\n"):
            raise ValueError(name)
        if name != "SHA256SUMS":
            payload = git("cat-file", "blob", oid.decode())
            if payload != (root / name).read_bytes():
                raise ValueError(f"unstaged change or checkout conversion in {name}")
            rows.append(f"{hashlib.sha256(payload).hexdigest()}  {name}\n")
    if not rows:
        raise SystemExit("Stage reviewed files first")
    (root / "SHA256SUMS").write_text("".join(sorted(rows, key=lambda x: x[66:])), encoding="utf8", newline="\n")


if __name__ == "__main__":
    main()
