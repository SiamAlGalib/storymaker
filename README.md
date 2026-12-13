# Storyora: project guide for AI assistants

Storyora makes vertical (1080 × 1920) story videos and images from templates. It is a static site (plain HTML, CSS and JavaScript, no build step), formerly named StoryMaker.

- Repo: `SiamAlGalib/storymaker`, branch `main`
- Hosting: GitHub Pages. Every push to `main` deploys through `.github/workflows/static.yml`
- The owner works in GitHub Codespaces (`/workspaces/storymaker`)

## Files

| Path | Purpose |
|---|---|
| `index.html` | Home page and template cards |
| `editor.html` | Canvas editor, template loading and video export |
| `templates/index.json` | List of published template filenames |
| `templates/<name>.json` | Template design |
| `templates/<name>.mp4` | Optional preview video for the home card (same base name) |
| `privacy.html`, `terms.html`, `cookies.html`, `disclaimer.html` | Legal pages |

## How templates work

1. The home page cards come from the `T` array in `index.html`. A card with no published template is only a placeholder.
2. The `<script id="my-tpl">` block in `index.html` reads `templates/index.json` and loads each template.
3. Its `SPOTS` object maps a template file to a card, by card name or position:
   `{"wedding.json": "Our Wedding", "past-memories.json": "#6"}`
4. A template not listed in `SPOTS` appears in a separate grid above the filters.
5. Clicking a published card opens `editor.html?t=<file>.json`. This is "visitor mode": Save becomes Download, and Layout and Saved are hidden.

## Template JSON

Top-level keys: `app`, `v` (must be `2`), `type` (`video` or `image`), `dur` (seconds), `id`, `name`, `cat`, `w`, `h`, `bg`, `bgImg` (optional), `thumb` (required for the home card, a data URI), `layers`.

Layer types are `photo`, `text` and `sticker`. Later layers are drawn on top.

Photo slot rules (follow `past-memories.json`):

- `"src": null` gives an empty "+ Photo N" slot for the visitor to fill
- `"frame": true` gives a white polaroid frame
- `"editable": true` marks it as changeable by visitors
- `"backdrop": true` on the first slot only: that photo also fills the background
- `bg` is dark (`#171a14`), with no preset background photo

`wedding.json` follows this pattern with 3 photo slots and 3 editable text layers.

## Add a template

1. Build it in `editor.html`, press Save, and untick "Keep my photos as the sample preview" if the slots should be empty. This also removes photos from the saved thumbnail.
2. Check the JSON against the photo slot rules above.
3. Put the `.json` (and optional `.mp4`) in `templates/`.
4. Add the filename to `templates/index.json`.
5. To place it on an existing card, add it to `SPOTS`.
6. Commit and push to `main`, wait for the Actions check, then hard refresh.

## Cautions

- `editor.html` and `index.html` have many later `<script>` and `<style>` blocks that override earlier code. Search the whole file before changing behaviour.
- Make small, targeted edits. Do not rewrite these files.
- Templates saved in the editor live in the browser's `localStorage` (`sm_templates`). They are not public until added to `templates/`.
- Commit `95feaff` was reverted by `c301c0a` at the owner's request. Do not restore it unless asked.
