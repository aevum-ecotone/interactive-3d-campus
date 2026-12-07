# Security policy

## Supported version

The `main` branch is supported.

## Reporting

Report vulnerabilities privately through GitHub Security Advisories for this repository. Do not open a public issue for an unpatched vulnerability.

## Project-specific security controls

- Production assets may stream from approved origins, but analytics, precise source coordinates, scan metadata, speech text, security-sensitive BIM, and campus operational data must not leave approved services. Public runtime assets must be stripped of private EXIF/GNSS and restricted BIM attributes.
- Voice guidance uses the browser Web Speech API. Available Microsoft Edge voices may be local or browser-managed; no repository API key is used.
- Never add secrets, access tokens, embedded credentials, `eval`, dynamic unapproved scripts, or untrusted HTML injection. Asset CDNs require an allowlist, immutable hashes, CORS policy, and documented retention/access controls.
- User-entered search text is filtered against in-memory data and must not be inserted with unsafe HTML.
- GitHub Actions use minimum permissions and pinned major action versions; Dependabot tracks action updates.
- CodeQL scans JavaScript on pushes, pull requests, and weekly schedule.
