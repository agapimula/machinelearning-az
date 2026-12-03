# Emil Kowalski skills

Vendored from https://github.com/emilkowalski/skills (commit 64eb3de), MIT License
(see `LICENSE-emilkowalski-skills`). Design-engineering and animation skills for Claude Code.

Update: `npx skills@latest add emilkowalski/skills` or re-copy `skills/*` from the upstream repo.

## Other vendored skills

- `impeccable/` — from https://github.com/pbakaus/impeccable (commit b49177d), Apache-2.0 (see `impeccable/LICENSE`, `impeccable/NOTICE.md`). Skill only; the optional design hook is not installed.
- `frontend-design/` — from https://github.com/anthropics/skills, Apache-2.0 (see `frontend-design/LICENSE.txt`).
- `taste-skill/` (skill name `design-taste-frontend`) — from https://github.com/Leonxlnx/taste-skill (commit f6b7657), MIT (see `taste-skill/LICENSE`).
- `hallmark/` — from https://github.com/nutlope/hallmark (commit 04977e1), MIT (see `hallmark/LICENSE`). Its optional scripts are not run automatically: `scripts/install-hook.mjs` would add a PostToolUse hook to Claude settings, and `scripts/imagegen.mjs` calls Together AI and needs `TOGETHER_API_KEY`.
