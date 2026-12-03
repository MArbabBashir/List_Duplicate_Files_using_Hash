import hashlib
from pathlib import Path


CHUNK_SIZE = 65536

def compute_file_hash(
        file_path: Path,
        algorithm: str = "sha256"
) -> tuple[str|None, str|None]:

    hasher = hashlib.new(algorithm)

    try:
        with file_path.open(mode="rb") as f:
            while True:
                chunk = f.read(CHUNK_SIZE)
                if not chunk:
                    break
                hasher.update(chunk)
        return hasher.hexdigest(), None
    except OSError as exc:
        return None, str(exc)

usr_path = "G:/Test/New Text Document.txt"
path = Path(usr_path)
hash, err = compute_file_hash(path)

print(hash, err)