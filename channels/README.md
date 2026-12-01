# Update channels

The production feed files will be:

| Channel | Manifest | Detached signature |
|---|---|---|
| Stable | `channels/stable.json` | `channels/stable.json.sig` |
| Beta | `channels/beta.json` | `channels/beta.json.sig` |

Raw feed URLs:

- Stable: `https://raw.githubusercontent.com/catpov0-source/catpyos-updates/main/channels/stable.json`
- Beta: `https://raw.githubusercontent.com/catpov0-source/catpyos-updates/main/channels/beta.json`

## Verification contract

1. Download the manifest as raw bytes and its detached `.sig` file.
2. Verify Ed25519 over the **exact downloaded manifest bytes** using a public key embedded/pinned in the installed CatPy Update Service. The signature file contains base64-encoded 64-byte Ed25519 signature data. The manifest's `key_id` is an identifier only; it never supplies or authenticates a public key. Key rotation must be explicitly versioned and authenticated by an already trusted key.
3. Reject missing signatures, unknown key IDs, malformed signatures, and invalid signatures. Do not parse or act on unverified manifest content.
4. Parse JSON strictly (reject duplicate keys and unknown schema versions) and validate against `schemas/channel-manifest.schema.json`.
5. Select a release compatible with the installed OS and device architecture.
6. Download the APK over HTTPS, verify its exact byte size and SHA-256, then verify Android package name, version code, and signing certificate against the installed application.
7. Only then invoke Android PackageInstaller. Android owns the final installation confirmation; CatPy cannot silently replace itself.

The signature endpoint is intentionally a detached signature over exact bytes; no JSON reserialization or implicit canonicalization is performed. The manifest must include `key_id`, matching the provisioned CI signing key identifier.

## Release rules

- Stable and Beta are independent feeds. Beta releases must never be published into Stable automatically.
- Each release entry is immutable once published. A corrected build gets a new version code/build and new release asset.
- APK asset names should be standardized as `CatPyOS-<version>-<version_code>.apk`.
- Release notes must be public and point to the matching GitHub Release.
- `version` is the CatPy OS semantic version; `version_code` is Android's monotonically increasing version code; `build` is the CI build number.
- `apk_sha256` is lowercase hexadecimal SHA-256 of the exact APK bytes.
- `signing_certificate_sha256` is the SHA-256 fingerprint of the APK signing certificate, represented as 64 hexadecimal characters.
- The minimum supported OS version is explicit; compatibility must not be inferred from a release tag.

## Activation status

Feeds are not active yet. Do not create empty or unsigned production feed files and do not point a released client at these endpoints until:

- an Ed25519 metadata-signing keypair has been generated and protected;
- the public key and key identifier have been pinned in CatPy Update Service;
- CI publication permissions and secrets have been configured;
- a real APK release has been verified and published;
- the resulting Stable/Beta manifest and detached signature have passed end-to-end verification.
