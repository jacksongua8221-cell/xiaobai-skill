import os
import shutil
import string
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional


class MigrationError(Exception):
    pass


@dataclass(frozen=True)
class CodexHome:
    path: Path
    method: str


@dataclass(frozen=True)
class MovedSkill:
    source: Path
    destination: Path


@dataclass(frozen=True)
class MigrationResult:
    moved: List[MovedSkill]
    skipped: List[Path]
    skills_dir: Path


@dataclass(frozen=True)
class InstallState:
    source_dir: Path
    skills_dir: Path
    skill_roots: List[Path]
    already_in_codex_skills: bool


def is_skill_dir(path: Path) -> bool:
    skill_file = path / "SKILL.md"
    if not path.is_dir() or not skill_file.is_file():
        return False
    try:
        text = skill_file.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return False
    return "name:" in text and "description:" in text


def find_skill_roots(source_dir: Path) -> List[Path]:
    source_dir = source_dir.resolve()
    if is_skill_dir(source_dir):
        return [source_dir]

    if not source_dir.is_dir():
        return []

    skills = []
    for child in sorted(source_dir.iterdir(), key=lambda p: p.name.lower()):
        if child.is_dir() and is_skill_dir(child):
            skills.append(child.resolve())
    return skills


def unique_destination(skills_dir: Path, skill_name: str) -> Path:
    base = skills_dir / skill_name
    if not base.exists():
        return base

    index = 1
    while True:
        candidate = skills_dir / f"{skill_name}{index}"
        if not candidate.exists():
            return candidate
        index += 1


def _drive_roots() -> List[Path]:
    roots = []
    for letter in string.ascii_uppercase:
        root = Path(f"{letter}:\\")
        if root.exists():
            roots.append(root)
    return roots


def _default_codex_candidates() -> List[Path]:
    home = Path.home()
    username = home.name
    candidates = [home / ".codex"]

    for drive in _drive_roots():
        candidates.append(drive / "Users" / username / ".codex")
        candidates.append(drive / ".codex")

    # Preserve order while removing duplicates.
    seen = set()
    unique = []
    for candidate in candidates:
        key = str(candidate).lower()
        if key not in seen:
            seen.add(key)
            unique.append(candidate)
    return unique


def find_codex_home(extra_candidates: Optional[Iterable[Path]] = None) -> CodexHome:
    env_home = os.environ.get("CODEX_HOME")
    if env_home:
        path = Path(env_home).expanduser()
        if path.exists():
            return CodexHome(path.resolve(), "CODEX_HOME")

    candidates = list(extra_candidates or []) + _default_codex_candidates()
    for candidate in candidates:
        if candidate.exists() and candidate.is_dir():
            return CodexHome(candidate.resolve(), "common-path scan")

    fallback = Path.home() / ".codex"
    return CodexHome(fallback.resolve(), "default fallback")


def codex_skills_dir(codex_home: Path) -> Path:
    return codex_home / "skills"


def is_within(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def detect_install_state(source_dir: Path, skills_dir: Path) -> InstallState:
    skills_dir = skills_dir.resolve()
    skill_roots = find_skill_roots(source_dir)
    already = bool(skill_roots) and all(is_within(skill, skills_dir) for skill in skill_roots)
    return InstallState(
        source_dir=source_dir.resolve(),
        skills_dir=skills_dir,
        skill_roots=skill_roots,
        already_in_codex_skills=already,
    )


def migrate_skills(source_dir: Path, skills_dir: Path) -> MigrationResult:
    source_dir = source_dir.resolve()
    skills_dir = skills_dir.resolve()
    state = detect_install_state(source_dir, skills_dir)

    if not state.skill_roots:
        raise MigrationError("当前路径没有检测到有效的 Skill 文件夹。")

    skills_dir.mkdir(parents=True, exist_ok=True)

    moved: List[MovedSkill] = []
    skipped: List[Path] = []

    for skill in state.skill_roots:
        if is_within(skill, skills_dir):
            skipped.append(skill)
            continue

        destination = unique_destination(skills_dir, skill.name)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(skill), str(destination))
        moved.append(MovedSkill(source=skill, destination=destination))

    return MigrationResult(moved=moved, skipped=skipped, skills_dir=skills_dir)


def app_base_dir() -> Path:
    import sys

    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def candidate_source_dirs() -> List[Path]:
    candidates = [app_base_dir(), Path.cwd()]
    desktop_skill = Path.home() / "Desktop" / "SKILL"
    candidates.append(desktop_skill)

    seen = set()
    result = []
    for candidate in candidates:
        key = str(candidate.resolve()).lower()
        if key not in seen and candidate.exists():
            seen.add(key)
            result.append(candidate.resolve())
    return result


def auto_detect_source_dir() -> Path:
    for candidate in candidate_source_dirs():
        if find_skill_roots(candidate):
            return candidate
    return app_base_dir()
