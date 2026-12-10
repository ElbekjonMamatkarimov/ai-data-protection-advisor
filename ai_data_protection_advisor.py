#!/usr/bin/env python3
"""Explainable local data-protection helper; it never claims hashes are reversible."""
import argparse, hashlib, json
from pathlib import Path

ALGORITHMS = {"sha256", "sha512", "sha3_256", "sha3_512", "blake2b", "blake2s"}

def digest(data: bytes, algorithm: str) -> str:
    if algorithm not in ALGORITHMS: raise ValueError(f"Unsupported algorithm: {algorithm}")
    return hashlib.new(algorithm, data).hexdigest()

def advise(task: str) -> dict:
    task = task.lower()
    if "password" in task:
        method = "Use a password-hashing library such as Argon2id, scrypt, or bcrypt with a unique salt."
    elif "secret" in task or "recover" in task or "decrypt" in task:
        method = "Use authenticated encryption with a standard library or audited package; hashing cannot recover original data."
    elif "integrity" in task or "file" in task:
        method = "Use SHA-256 or SHA-512 to create and later verify an integrity digest."
    else:
        method = "Choose hashing for integrity or fingerprints, and authenticated encryption when confidentiality and recovery are required."
    return {"task": task, "recommendation": method, "facts": ["Hashing is one-way in normal use.", "Encryption is reversible with the correct key.", "Encoding is not protection."], "safe_boundary": "This tool does not invent encryption or attempt hash reversal."}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="command", required=True)
    h = sub.add_parser("hash"); h.add_argument("value"); h.add_argument("--algorithm", default="sha256", choices=sorted(ALGORITHMS))
    v = sub.add_parser("verify"); v.add_argument("value"); v.add_argument("expected"); v.add_argument("--algorithm", default="sha256", choices=sorted(ALGORITHMS))
    a = sub.add_parser("advise"); a.add_argument("task")
    f = sub.add_parser("file"); f.add_argument("path", type=Path); f.add_argument("--algorithm", default="sha256", choices=sorted(ALGORITHMS))
    args = ap.parse_args()
    if args.command == "hash": out = {"operation": "hash", "algorithm": args.algorithm, "digest": digest(args.value.encode(), args.algorithm)}
    elif args.command == "verify": out = {"operation": "verify", "algorithm": args.algorithm, "matches": digest(args.value.encode(), args.algorithm).lower() == args.expected.lower()}
    elif args.command == "file": out = {"operation": "file_hash", "algorithm": args.algorithm, "path": str(args.path), "digest": digest(args.path.read_bytes(), args.algorithm)}
    else: out = advise(args.task)
    print(json.dumps(out, indent=2))

if __name__ == "__main__": main()
