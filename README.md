# Codex WeChat Auto Agent

This repository is a public, sanitized case study for a Codex-powered WeChat Official Account publishing workflow.

The contest demo was built around the article topic:

> 80元Codex充值靠谱吗？

On 2026-05-31, Codex was used to turn the topic into a lightweight image-text WeChat post, generate five vertical cards, upload them through the WeChat Official Account backend, save the draft, publish it, and verify the published state.

## What This Shows

- End-to-end content automation, from topic analysis to real platform publishing.
- A practical WeChat image-text workflow rather than a simulated demo.
- Browser automation for real backend states: editor entry, image upload, autosave, save as draft, publish, and status verification.
- A feedback loop where publishing failures are written back into the reusable skill.
- A clear split between contest-time output and later improvements.

## Timeline

- 2026-05-31: Contest-time demo using a local card renderer. The visuals were rough, but the publishing loop worked.
- 2026-06-01 and after: Workflow improved with image2 prompts, upload compression, publish verification, watermark checks, and stronger archiving rules.

The later image2 workflow is documented as a follow-up improvement. It is not represented as the original contest-time visual pipeline.

## Repository Structure

```text
case-studies/
  20260531-codex-80/
    article.md
    local-card-renderer.py
    preview.jpg
    images/
    retrospective.md
    submission.md
skill/
  wechat-mp-auto/
    SKILL.md
    references/workflow-summary.md
    scripts/
      wechat-browser.ts
      generate-images.py
      slides-template.json
SECURITY.md
```

## Privacy Notes

This public copy intentionally excludes:

- API keys, tokens, cookies, and browser profile data.
- Personal local paths and private machine configuration.
- WeChat login/session data.
- Private contest form links.
- Personal identity details not needed to understand the project.

## Running The Examples

The local card renderer in the case study uses Pillow:

```bash
python3 -m pip install pillow
python3 case-studies/20260531-codex-80/local-card-renderer.py
```

The publishing script is included as a reference implementation. It requires a logged-in browser session and should be reviewed before use against any real account.

The image generation script reads API credentials only from environment variables:

```bash
export EVOLINK_API_KEY="..."
python3 skill/wechat-mp-auto/scripts/generate-images.py --slides skill/wechat-mp-auto/scripts/slides-template.json --output ./out
```

Never commit real keys, browser profiles, cookies, or account-specific configuration.
