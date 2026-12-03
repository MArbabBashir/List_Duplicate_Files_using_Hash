from pathlib import Path
from hashing import compute_file_hash




def find_exact_duplicates(
    candidates: dict[int, list[Path]],
    algorithm: str = "sha256",
) -> tuple[dict[tuple[int, str], list[Path]], int, list[tuple[Path, str]]]:
    groups: dict[tuple[int, str], list[Path]] = {}
    errors: list[tuple[Path, str]] = []

    for size, paths in candidates.items():
        for file_path in paths:
            digest, err = compute_file_hash(file_path, algorithm=algorithm)
            if err or not digest:
                errors.append((file_path, err or "Hashing failed"))
                continue
            groups.setdefault((size, digest), []).append(file_path)

    duplicates = {key: paths for key, paths in groups.items() if len(paths) >= 2}
    reclaimable_bytes = sum(
        (len(paths) - 1) * size
        for (size, _digest), paths in duplicates.items()
    )
    return duplicates, reclaimable_bytes, errors
