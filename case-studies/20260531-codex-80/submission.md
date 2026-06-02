# Contest Submission Draft

## Work Name

Codex WeChat Image-Text Auto Publishing Agent

## One-Sentence Introduction

During the contest demo, Codex turned the topic "80元Codex充值靠谱吗？" into a lightweight WeChat image-text post and completed the real publishing loop from writing and card generation to upload, draft saving, publishing, and status verification.

## Highlights

1. This was not a mock demo. It operated inside the real WeChat Official Account backend and published an image-text post.
2. Codex handled topic understanding, risk-angle analysis, short-form copywriting, five card assets, and browser-driven publishing in one task chain.
3. The workflow covered real platform details: entering the image-text editor, filling the title and description, uploading images, waiting for autosave, saving as draft, publishing, and verifying the final state.
4. The contest-time visuals were rough and did not use image2. That weakness exposed real production problems around image quality, draft handling, browser lifecycle, publishing verification, and asset archiving.
5. After the demo, those lessons were written back into a reusable WeChat automation skill, including archive rules, draft/publish verification, upload validation, compressed image publishing, watermark checks, and image2-based follow-up generation.
6. The value of the work is not only one published article, but a workflow where Codex learns from one publishing run and becomes more stable on the next one.

## Materials

- Article: `article.md`
- Preview image: `preview.jpg`
- Card images: `images/`
- Local renderer used for the contest-time version: `local-card-renderer.py`
- Retrospective: `retrospective.md`

## Notes

The later image2 workflow is a follow-up improvement, not the original contest-time visual pipeline.
