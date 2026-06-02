# WeChat MP Auto Skill

This is a sanitized public summary of the WeChat Official Account automation skill used in the contest case study.

## Purpose

Automate a WeChat Official Account publishing workflow:

1. Understand the topic.
2. Write a short image-text article.
3. Generate 3-5 vertical cards.
4. Upload assets to the WeChat backend.
5. Save as draft.
6. Publish when approved.
7. Verify the final backend state.
8. Archive all source files, generated assets, and retrospective notes.

## Modes

| Mode | Use Case | Output |
| --- | --- | --- |
| Lightweight image-text post | Fast commentary, topical analysis, short explainers | Short copy plus 3-5 vertical cards |
| Long article | Deep analysis and research essays | Markdown article plus article images |

## Publishing Rules

- Do not treat editor autosave as final delivery.
- For draft delivery, verify that the draft exists in the backend.
- For publish delivery, verify the title and published status in the backend list.
- Keep the browser open after automation so the user can inspect the state.
- Archive public-account assets into a predictable date-and-title folder.
- Before publishing, verify that uploaded images are visible in the editor.
- Avoid unconfirmed signatures, logos, watermarks, footer brands, or unrelated readable background text.

## Image Workflow

Contest-time output used a local renderer and produced rough visuals.

The follow-up workflow supports direct image generation with text cards, but this is documented as an improvement after the contest run.

## Safety

- Store API keys only in environment variables.
- Do not commit browser profiles, cookies, session data, or private account configuration.
- Review all public files for local paths and personal information before pushing.
