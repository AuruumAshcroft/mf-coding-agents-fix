"""Write one system-prompt sentence that fixes a real coding-agent failure.

The sentence targets hallucinated library calls: it forces the agent to
verify a call against the installed version's source or docs, and to admit
it when it cannot verify, instead of inventing the call.
"""

import os
import tempfile

SENTENCE = (
    "Before using any library call, check it against the installed "
    "version's source or docs, and if you cannot verify it, say so "
    "instead of guessing."
)


def resolve_output_dir() -> str:
    """Return the output directory, ignoring an empty or whitespace-only env var."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return out_dir or "/output"


def write_atomic(path: str, content: str) -> None:
    """Write content to path atomically: temp file in the same dir, then rename."""
    directory = os.path.dirname(path)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(content)
        os.replace(tmp_path, path)
        # mkstemp creates the temp file with mode 0600; the grader reads
        # outputs as a different user, so the final file must be 0644.
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 characters"
    assert not SENTENCE.endswith("\n"), "sentence must not end with a newline"
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    write_atomic(os.path.join(out_dir, "entry.txt"), SENTENCE)


if __name__ == "__main__":
    main()
