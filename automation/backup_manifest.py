"""Create deterministic SHA-256 manifests for backup verification."""

import hashlib
from pathlib import Path


def build_manifest(paths: list[str | Path]) -> dict[str, str]:
    """Return sorted path-to-digest entries, streaming files in bounded chunks."""
    manifest = {}
    for item in paths:
        path = Path(item)
        if not path.is_file():
            raise FileNotFoundError(path)
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(65536), b""):
                digest.update(chunk)
        manifest[str(path)] = digest.hexdigest()
    return dict(sorted(manifest.items()))


if __name__ == "__main__":
    print("Import build_manifest(paths) to create a backup integrity manifest.")
