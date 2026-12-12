---
name: blog-post-writer
description: "Write, edit or translate this Astro blog's posts under src/content/blog, including Korean, English and Italian variants. Use for a post based on notes, a draft or a technical result, and for fixing blog voice, tags or translationOf. General prose and site code are outside this skill."
---

# Blog Post Writer

Identify the post, the author's own observation or decision, and the requested languages. If the material supports several stories, choose the one with the clearest first-hand evidence. Preserve a review request as feedback. For an edit, work from the existing text and leave unrelated posts alone.

## Author's voice

Start with the concrete situation. Use a dry first person for what the author did, saw or thinks. Attribute other people's findings and distinguish a measured result from the author's interpretation. Keep a failed attempt when it explains a decision. Publish only material cleared for the intended audience.

Use `copydesk` when available for general editing. The [post review](references/slop-review.md) and [voice checks](references/anti-patterns.md) cover this blog's conventions and also work on their own. For English, see the [voice examples](references/english-voice-guide.md). Translate the argument naturally, preserving the evidence, uncertainty and technical terms.

## Post identity

Check the collection schema in `src/content.config.ts` and the lookup in `src/lib/data-utils.ts`. Each post has a base ID. A translation points to that ID, even if the page opens in another language by default.

| File under `src/content/blog/{slug}/` | `lang` | `translationOf` | Template |
|---|---|---|---|
| `index.md` | `ko` | Omit | [Korean](templates/post-ko.md) |
| `index.en.md` | `en` | Base slug | [English](templates/post-en.md) |
| `index.it.md` | `it` | Base slug | [Italian](templates/post-it.md) |

Respect an existing base language and file extension. Draft in the requested language first. If a new translation lacks a base post, clarify what it should point to before creating files. For a single-language edit leave other variants untouched. For a post-wide edit keep existing translations aligned. Add new variants only on request.

Keep the publication date and tags consistent across variants. Preserve draft status unless the author asks to change it. Use an existing tag when it fits. Confirm new tags unless the author supplied them.

## Metadata check

From the repository root, run the [frontmatter reader](scripts/post_meta.py) with Python 3.10+ and PyYAML. The first command lists tags from the current collection. Replace `example-post` with the target slug to check the base and its variants.

```sh
python3 .agents/skills/blog-post-writer/scripts/post_meta.py
python3 .agents/skills/blog-post-writer/scripts/post_meta.py example-post
```

If PyYAML is unavailable, inspect the same frontmatter fields directly. Check the translated title and description in each language, then run `npm run build` when post files changed. Report any mismatch outside the requested scope without changing that variant.
