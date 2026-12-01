#!/usr/bin/env python3
"""Generate a local Ed25519 keypair for CatPy update-manifest signing.

Requires: python -m pip install cryptography
The private seed is written only to the selected local directory.
"""
import argparse
import base64
import os
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

parser = argparse.ArgumentParser()
parser.add_argument("--out-dir", required=True, help="Local directory for key material")
parser.add_argument("--key-id", default="catpy-update-2026-01")
args = parser.parse_args()

out = Path(args.out_dir).expanduser()
out.mkdir(parents=True, exist_ok=True, mode=0o700)
try:
    os.chmod(out, 0o700)
except OSError:
    pass

private_key = Ed25519PrivateKey.generate()
private_seed = private_key.private_bytes(
    encoding=serialization.Encoding.Raw,
    format=serialization.PrivateFormat.Raw,
    encryption_algorithm=serialization.NoEncryption(),
)
public_key = private_key.public_key().public_bytes(
    encoding=serialization.Encoding.Raw,
    format=serialization.PublicFormat.Raw,
)

def write_private(name, content):
    path = out / name
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(content)
        stream.write(b"\\n")
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass
    return path

private_path = write_private("private-seed.b64", base64.b64encode(private_seed))
public_path = write_private("public-key.b64", base64.b64encode(public_key))
key_id_path = write_private("key-id.txt", args.key_id.encode("ascii"))

print("Ed25519 update signing keypair generated.")
print(f"Private seed (keep secret): {private_path}")
print(f"Public key (safe to embed in the updater): {public_path}")
print(f"Key identifier: {key_id_path}")
print("Never commit or send private-seed.b64 to chat. Add its contents only as the CATPY_UPDATE_ED25519_PRIVATE_KEY_B64 Actions secret.")
