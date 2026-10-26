import hashlib
import json
import os
import sys

EXCLUDE_DIRS = {".git", "node_modules", "__pycache__", ".venv", "tmp"}


def hash_file(path):
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            while chunk := f.read(8192):
                h.update(chunk)
        return h.hexdigest()
    except Exception:
        return None


def generate_manifest(target_dir):
    manifest = {}
    target_dir = os.path.abspath(target_dir)

    for root, dirs, files in os.walk(target_dir):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for f in files:
            full_path = os.path.join(root, f)
            rel_path = os.path.relpath(full_path, target_dir)
            file_hash = hash_file(full_path)
            if file_hash:
                manifest[rel_path] = {
                    "hash": file_hash,
                    "mtime": os.path.getmtime(full_path),
                    "size": os.path.getsize(full_path),
                }
    return manifest


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    output_file = sys.argv[2] if len(sys.argv) > 2 else "manifest.json"

    data = generate_manifest(target)
    with open(output_file, "w") as f:
        json.dump(data, f, indent=2)

    print(f"Manifest written to {output_file} ({len(data)} entries)")
