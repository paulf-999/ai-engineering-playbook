"""Stand-in commands for tests, such as a fake gh, kept and reused between runs so macOS scans each only once."""

import hashlib
import os
import tempfile
from pathlib import Path


def write_stub(path, text):
    """Put an executable holding text at path, as a link to a kept copy, and return path."""
    # macOS scans a new executable on its first run, which can take seconds, even for a copy of one it has scanned
    # a stub's text must therefore hold no temporary path, so take one from an environment variable or "$0" instead
    kept_dir = Path(tempfile.gettempdir()) / f"playbook_test_stubs_{os.getuid()}"
    kept_dir.mkdir(mode=0o700, exist_ok=True)
    kept = kept_dir / hashlib.sha256(text.encode()).hexdigest()
    if not kept.exists():
        # written elsewhere, then moved, so a test running in parallel never runs half a stub
        descriptor, draft = tempfile.mkstemp(dir=kept_dir)
        with os.fdopen(descriptor, "w") as file:
            file.write(text)
        Path(draft).chmod(0o700)
        Path(draft).replace(kept)
    path.symlink_to(kept)
    return path
