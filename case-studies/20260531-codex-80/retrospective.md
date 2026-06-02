# Retrospective

## What Worked

- Codex completed the content production loop for a real WeChat Official Account post.
- The topic was converted into a short, risk-aware article and five image-text cards.
- Browser automation reached the real platform backend and handled the key publishing steps.
- The workflow revealed exactly where a content automation agent needs stronger guardrails.

## What Was Weak

- The contest-time card design was rough because it used a local Pillow renderer instead of a stronger image generation workflow.
- The first publishing flow did not treat "autosaved" as different from "saved as draft" or "published".
- Browser lifecycle handling was too aggressive; closing the browser made it harder for the user to manually verify or recover.
- The initial workflow did not archive all public-account assets into a single predictable desktop folder.

## Improvements Added After The Demo

- A strict archive rule for WeChat assets: one date-and-title folder per article.
- Explicit draft saving and publish verification.
- Keeping the browser open after automation finishes.
- Image upload validation before publishing.
- Compressed upload images to avoid transfer failures.
- A rule against unconfirmed watermarks, signatures, logos, or footer brands.
- A follow-up image2 workflow for higher-quality direct text cards.

## Main Lesson

For a publishing agent, success is not only "the content appeared in the editor." The reliable endpoint is a verified platform state: either a visible saved draft or a published item that appears in the backend list.
