# Emil Kowalski skills

Vendored from https://github.com/emilkowalski/skills (commit 64eb3de), MIT License
(see `LICENSE-emilkowalski-skills`). Design-engineering and animation skills for Claude Code.

Update: `npx skills@latest add emilkowalski/skills` or re-copy `skills/*` from the upstream repo.

## Other vendored skills

- `impeccable/` — from https://github.com/pbakaus/impeccable (commit b49177d), Apache-2.0 (see `impeccable/LICENSE`, `impeccable/NOTICE.md`). Skill only; the optional design hook is not installed.
- `frontend-design/` — from https://github.com/anthropics/skills, Apache-2.0 (see `frontend-design/LICENSE.txt`).
- `taste-skill/` (skill name `design-taste-frontend`) — from https://github.com/Leonxlnx/taste-skill (commit f6b7657), MIT (see `taste-skill/LICENSE`).
- `hallmark/` — from https://github.com/nutlope/hallmark (commit 04977e1), MIT (see `hallmark/LICENSE`). Its optional scripts are not run automatically: `scripts/install-hook.mjs` would add a PostToolUse hook to Claude settings, and `scripts/imagegen.mjs` calls Together AI and needs `TOGETHER_API_KEY`.

## Herk Edit Kit (video editing)

From https://github.com/nateherkai/herk-edit-kit (commit 10511e5). MIT (`LICENSE-herk-edit-kit`), plus the kit's use permission (`PIPELINE-USE-PERMISSION-herk-edit-kit.txt`). The bundled HyperFrames skills (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `gsap`) are Apache-2.0 (`LICENSE-hyperframes`).

Skills: edit-video, short-form-edit, short-form-video, cut-silences, cut-mistakes, video-storytelling, make-a-video, motion-showreel, hyperframes-video-beats, style-library, website-to-hyperframes, hyperframes, hyperframes-cli, hyperframes-registry, gsap.

The skills call scripts by paths like `scripts/cut-silences.mjs`. Those live in the full kit at `/herk-edit-kit`, so run video work from that folder. Setup there: `npm ci && npm run setup && npm test`. Needs Node 22+, FFmpeg and Chromium. The sample footage (`video-projects/`, `examples/showcase/`, about 400 MB) and Nate's own brand images were left out. Transcription uses ElevenLabs by default (`ELEVENLABS_API_KEY` in `herk-edit-kit/.env`, which is never committed); local Whisper or a supplied transcript also work.
