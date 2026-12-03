from os.path import pathsep
from pathlib import Path

def group_by_size(
        files: list[Path]
) ->   tuple[dict[int, list[Path]], list[tuple[Path, str]]]:

    size_groups: dict[int, list[Path]] = {}
    errors:     list[tuple[Path, str]] = []


    for file_path in files:
        try:
            byte_size = file_path.stat().st_size
            size_groups.setdefault(byte_size, []).append(file_path)
        except OSError as exc:
            errors.append((file_path, str(exc)))
    candidates = {
        size: paths
        for size, paths in size_groups.items()
        if len(paths) >=2
    }
    return candidates, errors




# group = {}
#
# for index, file_path in enumerate(files):
#     group[index] = [file_path]