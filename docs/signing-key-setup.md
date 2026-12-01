# Provision the update signing key

The Ed25519 key signs the channel metadata, not the APK. The APK continues to use the existing permanent Android application signing certificate.

## 1. Generate the keypair locally

On a trusted machine or in Termux with Python and `cryptography` installed:

```bash
python -m pip install cryptography
python tools/generate_update_key.py --out-dir "$HOME/catpy-update-signing" --key-id catpy-update-2026-01
```

The generator creates:
- `private-seed.b64` — secret 32-byte Ed25519 seed, file mode 0600.
- `public-key.b64` — public key, safe to copy into the future CatPy Update Service.
- `key-id.txt` — public key identifier.

Keep an offline backup of the private seed in a secure password manager or encrypted backup. Do not commit it, upload it to the public repository, send it in chat, or include it in the APK. Do not regenerate the key after publishing manifests unless performing an explicit key-rotation procedure.

## 2. Create a narrowly scoped GitHub token

Create a fine-grained personal access token restricted to only:

`catpov0-source/catpyos-updates`

Grant repository permissions:
- Contents: Read and write
- Metadata: Read (automatically required)

Do not grant access to `catpyos-android-build` or unrelated repositories.

## 3. Add Actions secrets to the private build repository

Open the private repository:
Settings → Secrets and variables → Actions → New repository secret.

Add:

| Secret | Value |
|---|---|
| `CATPY_UPDATE_REPO_TOKEN` | Fine-grained token from step 2 |
| `CATPY_UPDATE_ED25519_PRIVATE_KEY_B64` | Exact contents of local `private-seed.b64` |
| `CATPY_UPDATE_ED25519_KEY_ID` | Exact contents of `key-id.txt` |

Never paste secret values into a chat or commit them to either repository.

## 4. Pin the public key in CatPy

Before activating update feeds, the CatPy Update Service must embed the exact 32-byte public key from `public-key.b64` and accept only the corresponding key ID. The client must verify the detached Ed25519 signature over the exact manifest bytes before trusting any JSON fields.

This is a future signed CatPy APK change. Until that client implementation is shipped and verified, do not enable public feed publication.

## 5. First publication

The current installed baseline is CatPy OS 0.66.0 / Android versionCode 660. The publisher intentionally refuses to create the first public feed entry at or below versionCode 660. Publish a newer build first.

In the private repository, run the Android workflow manually:
- `publish_public_updates = true`
- Select `beta` for the first test publication.
- Select `stable` only after Beta has been tested and explicitly approved.

The workflow uploads only the APK to the public repository. Source archives remain in the private repository.
