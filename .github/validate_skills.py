import re
import subprocess
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
MARKDOWN = MarkdownIt()


def tracked_files():
    entries = subprocess.check_output(
        ["git", "ls-files", "--stage", "-z"], cwd=ROOT, text=True
    )
    for entry in entries.split("\0")[:-1]:
        metadata, name = entry.split("\t", 1)
        yield metadata.split()[0], PurePosixPath(name)


def check_frontmatter(path, source, skill):
    match = re.match(r"\A---\n(.*?)\n---(?:\n|\Z)", source, re.DOTALL)
    if not match:
        yield f"{path}: missing YAML frontmatter"
        return

    try:
        metadata = yaml.safe_load(match[1])
    except yaml.YAMLError as error:
        yield f"{path}: invalid YAML: {error}"
        return

    if not isinstance(metadata, dict):
        yield f"{path}: frontmatter must be a mapping"
        return

    if metadata.get("name") != skill.name:
        yield f"{path}: name must match the directory ({skill.name})"
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        yield f"{path}: description must contain 1–1024 characters"
    if not source[match.end():].strip():
        yield f"{path}: missing skill instructions"


def check_links(path, source, package, files):
    for block in MARKDOWN.parse(source):
        for token in block.children or ():
            attribute = {"link_open": "href", "image": "src"}.get(token.type)
            if not attribute:
                continue
            href = token.attrGet(attribute)
            try:
                link = urlsplit(href)
            except ValueError:
                yield f"{path}: invalid link ({href})"
                continue
            if link.scheme in {"http", "https", "mailto"}:
                continue
            if link.scheme or link.netloc or link.path.startswith("/"):
                yield f"{path}: link must stay inside the skill package ({href})"
                continue
            if not link.path:
                continue
            target = (ROOT / path.parent / unquote(link.path)).resolve()
            package_root = ROOT / package
            if not target.is_relative_to(package_root):
                yield f"{path}: link leaves the skill package ({href})"
                continue
            target_path = PurePosixPath(target.relative_to(ROOT).as_posix())
            if target_path not in files and not any(target_path in file.parents for file in files):
                yield f"{path}: link points to an untracked or missing target ({href})"


def check_skill(skill, files):
    if len(skill.name) > 64 or not SKILL_NAME.fullmatch(skill.name):
        yield f"{skill}: invalid Agent Skills directory name"

    entrypoint = skill / "SKILL.md"
    if entrypoint not in files:
        yield f"{entrypoint}: missing skill entrypoint"

    for role in ("input", "output"):
        prefix = skill / "examples" / role
        examples = (
            path for path in files
            if prefix in path.parents
            or (path.parent == prefix.parent and path.name.startswith(f"{role}."))
        )
        if not any(examples):
            yield f"{skill}: add examples/{role}.<extension> or files in examples/{role}/"

    for path in sorted(files):
        if path.suffix.lower() != ".md":
            continue
        try:
            source = (ROOT / path).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            yield f"{path}: cannot read Markdown: {error}"
            continue
        if path == entrypoint:
            yield from check_frontmatter(path, source, skill)
            _, _, source = source.partition("\n---\n")
        yield from check_links(path, source, skill, files)


def main():
    errors = []
    packages = {}
    for mode, path in tracked_files():
        if ".DS_Store" in path.parts or any(fnmatchcase(part, ".*-local") for part in path.parts[:-1]):
            errors.append(f"{path}: private workspace files must stay untracked")
        if path.parts[0] != "skills":
            continue
        if len(path.parts) < 3 or mode not in {"100644", "100755"}:
            errors.append(f"{path}: skills must contain regular files under skills/<id>/")
            continue
        package = PurePosixPath(*path.parts[:2])
        packages.setdefault(package, set()).add(path)

    for package, files in sorted(packages.items()):
        errors.extend(check_skill(package, files))
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Validated {len(packages)} skill package(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
