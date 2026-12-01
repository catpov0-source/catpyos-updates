# CI publication setup

The build repository remains private: `catpov0-source/catpyos-android-build`.

The publication workflow runs from that private repository and writes only public release artifacts and channel metadata here. It must not copy source archives, patch scripts, build logs, or private repository contents into this repository.

For step-by-step Ed25519 key generation and token setup, see [signing-key-setup.md](signing-key-setup.md).

## Required private-repository Actions configuration

Add these Actions secrets to `catpyos-android-build`:

- `CATPY_UPDATE_REPO_TOKEN`: fine-grained GitHub token restricted to `catpov0-source/catpyos-updates`, with Contents: Read and write and Metadata: Read. No access to the private source repository is needed by this token.
- `CATPY_UPDATE_ED25519_PRIVATE_KEY_B64`: base64-encoded 32-byte Ed25519 private seed. Generate and retain it in a secure offline/password-manager environment. Never commit it or print it in workflow logs.
- `CATPY_UPDATE_ED25519_KEY_ID`: stable public key identifier (for example `catpy-update-2026-01`). This identifies the key operationally; the updater must pin the actual public key bytes, not trust a key merely because its ID appears in a manifest.

The workflow must fail closed if any required secret is absent or invalid. Do not silently publish unsigned metadata.

## Public key pinning

Before enabling client-side update checks, provision the matching Ed25519 public key in CatPy Update Service and ship it in a signed CatPy OS APK update. The private key above is only for CI signing. Never place the private key in the APK or this public repository.

Key rotation requires a transition authenticated by an already pinned key, or a separately trusted application update. An arbitrary new key fetched from this public repository is not trusted.

## Publication sequence

1. Build and verify the APK with the existing permanent Android signing certificate.
2. Create a public GitHub Release and upload the APK only. Do not upload the private source ZIP.
3. Calculate APK SHA-256 and exact byte size from the built file.
4. Generate the channel manifest using the checked-in JSON Schema.
5. Sign the exact manifest bytes with Ed25519; publish detached base64 signature as `channels/<channel>.json.sig`.
6. Update `channels/<channel>.json` and its signature in the public repository.
7. Verify the public raw URLs and signature after publication.

## Initial activation

Publication must remain disabled until all secrets are configured and a client release contains the matching pinned public key and strict verification implementation. The workflow should be manually enabled for an explicit channel and release only; it must not automatically promote every debug build to Stable.
