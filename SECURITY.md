# Security And Privacy

This repository is a sanitized public case study.

Before pushing, the public copy was checked for common secret patterns and local personal paths. The repository should not contain API keys, GitHub tokens, WeChat cookies, browser profiles, or private form links.

## What Must Stay Out

- API keys and bearer tokens.
- GitHub tokens.
- WeChat cookies, sessions, profiles, QR login data, and account IDs.
- Local absolute paths.
- Private user names, personal emails, phone numbers, and addresses.
- Private competition submission links.

## Safe Configuration Pattern

Use environment variables for runtime secrets:

```bash
export EVOLINK_API_KEY="..."
export EVOLINK_BASE_URL="https://api.evolink.ai"
```

Do not commit `.env`, browser profile directories, screenshots with account identifiers, or generated logs that contain tokens.
