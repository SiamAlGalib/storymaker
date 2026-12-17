# Templatewing: project guide for AI assistants

Templatewing makes vertical (1080 × 1920) story videos and images from templates. It is a static site (plain HTML, CSS and JavaScript, no build step), formerly named StoryMaker.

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

## How to create a template

Example name used below: `my-template`.

### 1. Design it
1. Start the local server: `python3 -m http.server 8000`
2. Open `editor.html` through the forwarded port (Ports tab in Codespaces).
3. Pick a layout from **Layout**, or add photo slots, text and stickers yourself.
4. Press **Play** to check the animation.

### 2. Save it
1. Press **Save template**.
2. Untick **Keep my photos as the sample preview** if your photos should not be public.
3. Keep the downloaded `.json` file and the preview video (`card-preview.mp4`).

### 3. Add the files
Put both files in `templates/` with the same lowercase name, without spaces:

- `templates/my-template.json`
- `templates/my-template.mp4`

### 4. Publish it in the list

    python3 -c "import json;p='templates/index.json';l=json.load(open(p));n='my-template.json';n in l or l.append(n);json.dump(l,open(p,'w'))"

### 5. Show it on a home page card
In `index.html`, find `SPOTS` and add the file name with the exact card title:

    "my-template.json": "Card Title",

A template that is not in `SPOTS` appears in a separate grid instead.

### 6. Test and publish
1. Open `editor.html?t=my-template.json` and check that photos and text can be changed.
2. Check the card on the home page.
3. Publish:

       git add -A
       git commit -m "Add my-template"
       git push origin main

4. Wait for the GitHub Actions deploy, then hard refresh (Ctrl+Shift+R).

### Notes
- File names are case-sensitive on GitHub Pages.
- Keep preview videos small so the home page loads quickly.
- If a template uses a new editor effect, publish `editor.html` together with it.
- The Trending box is set separately in `index.html`; `SPOTS` does not change it.
