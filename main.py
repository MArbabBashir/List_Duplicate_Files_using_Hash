from pathlib import Path
from group_files import group_by_size
from hashing import compute_file_hash
from extract import  find_exact_duplicates

print("Program to find duplicate files in Root-Dir using Hashing Algorithm")

def list_files(root_dir:str) -> tuple[list[Path], list[tuple[Path,str]]]:
    base_path = Path(root_dir)
    found_files: list[Path] = []
    errors:list[tuple[Path, str]] = []

    try:

        if not base_path.exists() or not base_path.is_dir():
            return found_files, errors
    except OSError as exc:
        errors.append((base_path, str(exc)))
        return found_files, errors


# iterdir lists the files and folders directly under the root
# rglob lists all the files and folders/subfolder

    try:
        entries = base_path.rglob("*")
    except OSError as exc:
        errors.append((base_path, str(exc)))
        return found_files, errors

    for entry in entries:
       try:
           if entry.is_file():
               found_files.append(entry)
       except OSError as exc:
           errors.append((entry, str(exc)))
    return found_files, errors

if __name__ == '__main__':
    usr_path = "G:/Test"
    files, errors = list_files(usr_path)

    for file in files:
        print(file)

    for err_path, message in errors:
        print(f"Error on {err_path}: {message}")

    candidates, errors = group_by_size(files)
    print("\n--- Candidate Size Groups (2+ files) ---")

    for byte_size, paths in candidates.items():

        print(f"byte_size: {byte_size}")
        for p in paths:
            hash, err = compute_file_hash(p)
            if err is not None or hash is None:
                print(f"hash error: {err}")
            else:
                print(f"hash: {hash}")


    for err_path, message in errors:
        print(f"Size error on {err_path}: {message}")

    duplicates, reclaimable_bytes, hash_Errors = find_exact_duplicates(candidates)
    print("\n--- Exact Duplicates ---")

    for (byte_size, digest), dup_paths in duplicates.items():
        print(f"byte_size: {byte_size}, {digest}")
        for dup_path in dup_paths:
            print(f"dup_path: {dup_path}")
    for err_path, message in errors:
        print(f"Size error on {err_path}: {message}")
    print(f"\n--- Reclaimable Duplicates: {reclaimable_bytes} ------")


