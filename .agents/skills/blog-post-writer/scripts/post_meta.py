"""List blog tags or check the language links for a single post. Run from the repo root."""

import argparse
from pathlib import Path
from typing import Any

import yaml

BLOG = Path("src/content/blog")


def frontmatter(path: Path) -> dict[str, Any]:
    """Read the YAML header without processing the post body."""
    lines: list[str] = []
    with path.open(encoding="utf-8-sig") as source:
        if source.readline().strip() != "---":
            raise ValueError(f"{path}: missing YAML header")
        for line in source:
            if line.rstrip() == "---":
                break
            lines.append(line)
        else:
            raise ValueError(f"{path}: missing end of YAML header")
    data = yaml.safe_load("".join(lines))
    if not isinstance(data, dict):
        raise TypeError(f"{path}: expected a YAML mapping")
    tags = data.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(tag, str) for tag in tags):
        raise ValueError(f"{path}: expected a list of tags")
    return data


def check_variants(slug: str) -> None:
    """Check a post's base and translations without requiring every language."""
    if not slug or Path(slug).name != slug or slug == "..":
        raise ValueError("expected a single post slug")
    folder = BLOG / slug
    files = sorted(p for p in folder.glob("index*") if p.suffix in {".md", ".mdx"})
    bases = [p for p in files if p.stem == "index"]
    if len(bases) != 1:
        raise ValueError(f"{slug}: expected one base post")
    base = frontmatter(bases[0])
    seen: set[str] = set()
    for path in files:
        post = frontmatter(path)
        lang = post.get("lang", "ko")
        if lang not in ("ko", "en", "it") or lang in seen:
            raise ValueError(f"{path}: unknown or duplicate language")
        seen.add(lang)
        if path == bases[0]:
            if "translationOf" in post:
                raise ValueError(f"{path}: remove translationOf from the base")
        elif path.stem != f"index.{lang}" or post.get("translationOf") != slug:
            raise ValueError(f"{path}: check filename, lang and translationOf")
        for field in ("date", "tags"):
            if post.get(field) != base.get(field):
                raise ValueError(f"{path}: {field} differs from the base")
    print(f"{slug}: {', '.join(sorted(seen))}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", nargs="?")
    args = parser.parse_args()
    try:
        if args.slug is not None:
            check_variants(args.slug)
        else:
            if not BLOG.is_dir():
                raise ValueError("run from the blog repository root")
            paths = (p for p in BLOG.rglob("*") if p.suffix in {".md", ".mdx"})
            for tag in sorted(
                {tag for p in paths for tag in frontmatter(p).get("tags", [])}
            ):
                print(tag)
    except (OSError, TypeError, ValueError, yaml.YAMLError) as error:
        parser.error(str(error))
