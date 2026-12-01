# CatPy OS Updates

This is the public distribution repository for official CatPy OS Android updates.

- Source code and CI build implementation remain in the private `catpyos-android-build` repository.
- This repository contains public update metadata, release notes, and distributable APK release assets.
- Stable and Beta are separate channels.
- The updater must verify the detached Ed25519 manifest signature **before parsing or trusting any manifest fields**, then verify the APK SHA-256 and Android package signing certificate before handing the APK to Android Package Installer.
- An absent or invalid manifest signature is a hard failure. There is no unsigned fallback.

## Repository layout

- `schemas/channel-manifest.schema.json` — JSON Schema for channel manifests.
- `examples/channel-manifest.example.json` — illustrative, non-production example. It must never be consumed as an update feed.
- `channels/README.md` — channel endpoints and publication contract.
- GitHub Releases — APK distribution assets and human-readable release notes.

## Planned feed endpoints

- Stable: `https://raw.githubusercontent.com/catpov0-source/catpyos-updates/main/channels/stable.json`
- Beta: `https://raw.githubusercontent.com/catpov0-source/catpyos-updates/main/channels/beta.json`

The feeds are not active until signing keys are provisioned, the CatPy Update Service pins the corresponding public key, and the first signed release is published.

## Security

Never commit private signing keys, Android keystores, passwords, access tokens, or signing secrets to this repository. Private manifest-signing material belongs in a protected secret store or offline signing environment. The Android APK signing key remains the existing permanent application signing key and is distinct from the Ed25519 metadata-signing key.

See [channels/README.md](channels/README.md) for the publication contract, [docs/ci-publishing.md](docs/ci-publishing.md) for the private CI integration, and [docs/signing-key-setup.md](docs/signing-key-setup.md) for safe key provisioning. A local Ed25519 key generator is provided at [tools/generate_update_key.py](tools/generate_update_key.py).
