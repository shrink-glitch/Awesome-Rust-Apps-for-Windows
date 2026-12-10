# Contributing

Thanks for helping. This list only includes **open-source apps written in Rust that run on Windows**.

## What qualifies

- Source is public and under an open-source licence.
- Written (mostly) in Rust.
- Has real Windows support: an installer (`.exe`/`.msi`), a winget/Scoop/Chocolatey package, Windows release builds, or a stated Windows build. Apps that are macOS-only or only *plan* Windows support are left out.
- If Windows support is a preview or beta, it can be listed with a short note.

## How to add an app

Easiest: [open a "Suggest an app" issue](../../issues/new?template=suggest-app.yml).

Or send a pull request that edits `apps.json` only (the README and site are generated from it). Each entry looks like:

```json
{
  "name": "AppName",
  "url": "https://github.com/owner/repo",
  "repo": "owner/repo",
  "desc": "One sentence on what it does, no marketing.",
  "cat": "Tools & Utilities",
  "sub": "Terminals & SSH",
  "platforms": ["Windows", "macOS", "Linux"],
  "note": ""
}
```

- `sub` is only used for the "Tools & Utilities" category.
- Keep descriptions short, factual and free of OS claims that aren't true for Windows.
- No duplicates: search `apps.json` for the repo URL first.
