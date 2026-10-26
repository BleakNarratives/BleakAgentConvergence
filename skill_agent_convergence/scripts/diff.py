import json
import sys


def compare_manifests(local_path, remote_path):
    with open(local_path) as f1, open(remote_path) as f2:
        local, remote = json.load(f1), json.load(f2)

    local_keys, remote_keys = set(local.keys()), set(remote.keys())

    added_on_remote = remote_keys - local_keys
    removed_on_remote = local_keys - remote_keys
    common_keys = local_keys & remote_keys

    modified = {
        k: {"local": local[k]["hash"], "remote": remote[k]["hash"]}
        for k in common_keys
        if local[k]["hash"] != remote[k]["hash"]
    }

    return {
        "added_on_remote": list(added_on_remote),
        "removed_on_remote": list(removed_on_remote),
        "modified": modified,
    }


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python diff.py <local_manifest.json> <remote_manifest.json>")
        sys.exit(1)

    result = compare_manifests(sys.argv[1], sys.argv[2])
    print(json.dumps(result, indent=2))
