# Workflow Summary

## Contest-Time Flow

1. Topic: "80元Codex充值靠谱吗？"
2. Generate short article copy.
3. Render five vertical image cards with a local Python script.
4. Open WeChat Official Account backend through browser automation.
5. Enter the image-text publishing page.
6. Upload the card images.
7. Fill title and description.
8. Wait for editor autosave.
9. Save as draft.
10. Publish after manual confirmation.
11. Verify the published state in the backend list.

## Follow-Up Improvements

The contest run exposed several practical automation gaps. These were added to the reusable workflow:

- A draft state is not the same as editor autosave.
- A published state must be verified from the backend list.
- Browser windows should remain open for human inspection.
- Generated assets should be archived in a stable article folder.
- Upload images should be compressed if the platform rejects large PNG files.
- If uploaded images are not visible, automation must stop before publishing.
- Public-facing cards should not include unconfirmed watermarks or footer brands.
- High-quality image generation should be treated as a separate visual workflow, not confused with the contest-time local renderer.

## Public Release Checklist

- Remove local absolute paths.
- Remove personal author details unless explicitly intended for publication.
- Remove API keys, tokens, cookies, sessions, and browser profiles.
- Remove private form links.
- Keep only repo-relative paths.
- Clearly label contest-time work versus follow-up improvements.
