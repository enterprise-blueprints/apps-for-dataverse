"""Check, prepare and publish solution releases.

Usage (from the repository root):
    python .scripts/release.py status
    python .scripts/release.py check <module-folder> [--major]
    python .scripts/release.py prepare <module-folder> [--major | --version 1.3.0.0]
    python .scripts/release.py publish <module-folder>

check    runs the release checks and changes nothing.
The release version comes from the changelog's Unreleased section: any
Added, Changed or Removed entry raises Minor, including **Breaking:** ones,
and Fixed alone raises Build, counted from the last release. Major goes up
only with --major, which the maintainer asks for at a public release, so
several breaking changes between public releases don't add up to several
major versions.
If Solution.xml is already higher, because a dev environment needed a managed
upgrade, its version is used. --version overrides both.

prepare  runs the checks, sets Solution.xml to the release version, stamps the changelog with the version and today's date,
         builds the Release packages into .releases/<module>/v<version>/ with
         release notes, and stages the changelog. It doesn't commit, tag or push.
publish  creates the tag <module>/v<version>, pushes it and creates the GitHub
         release with the notes and both packages. Run it only after the release
         commit is pushed and the maintainer says go.

See docs/releasing.md for the process this supports.
"""
import argparse
import datetime
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RELEASES = ROOT / ".releases"
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+\.\d+$")


def run(cmd, cwd=ROOT, check=True):
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and result.returncode != 0:
        raise SystemExit(f"Command failed: {' '.join(map(str, cmd))}\n{result.stdout}\n{result.stderr}")
    return result


def vtuple(v):
    return tuple(int(x) for x in v.split("."))


class Solution:
    def __init__(self, folder: Path):
        self.folder = folder
        self.rel = folder.relative_to(ROOT).as_posix()
        self.key = folder.name
        xml = (folder / "src" / "Other" / "Solution.xml").read_text(encoding="utf-8-sig")
        manifest = xml.split("<Publisher>")[0]
        self.unique_name = re.search(r"<UniqueName>([^<]+)</UniqueName>", manifest).group(1)
        self.version = re.search(r"<Version>([^<]+)</Version>", manifest).group(1)
        name = re.search(r'<LocalizedName description="([^"]*)" languagecode="1033"', manifest)
        self.display_name = name.group(1) if name else self.unique_name
        self.short_name = self.display_name.replace("App Base - ", "", 1)
        deps = re.search(r"<MissingDependencies>(.*?)</MissingDependencies>", xml, re.S)
        required = re.findall(r'<Required [^>]*solution="([a-z0-9_]+) \(([\d.]+)\)"', deps.group(1)) if deps else []
        self.requires = {}
        for name, version in required:
            if name.startswith("appbase_") and name != self.unique_name:
                if name not in self.requires or vtuple(version) > vtuple(self.requires[name]):
                    self.requires[name] = version
        self.changelog = folder / "CHANGELOG.md"

    @property
    def layer(self):
        if self.rel == "core":
            return 0, "Core"
        if self.rel.startswith("features/"):
            return 1, "Features"
        if self.rel.startswith("foundation/"):
            return 2, "Foundation"
        return 3, "Domain"

    def released_versions(self):
        """Versions with a tag, plus versions with a dated changelog section (releases from before tags were used)."""
        tags = run(["git", "tag", "--list", f"{self.key}/v*"]).stdout.split()
        found = {t.split("/v", 1)[1] for t in tags if VERSION_RE.match(t.split("/v", 1)[1])}
        if self.changelog.exists():
            found |= set(re.findall(r"^## \[(\d+\.\d+\.\d+\.\d+)\] - \d{4}-\d{2}-\d{2}", self.changelog.read_text(encoding="utf-8"), re.M))
        return sorted(found, key=vtuple)

    def last_release(self):
        released = self.released_versions()
        return released[-1] if released else None

    def unreleased_section(self):
        if not self.changelog.exists():
            return None
        text = self.changelog.read_text(encoding="utf-8").replace("\r\n", "\n")
        m = re.search(r"^## Unreleased[ \t]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
        return m.group(1).strip() if m else None


def next_version(sol, major=False):
    """The version the next release gets, worked out from the Unreleased entries. Major goes up only when asked."""
    base = sol.last_release()
    section = sol.unreleased_section() or ""
    if not base:
        return sol.version if VERSION_RE.match(sol.version) else None
    major_release = major
    major, minor, build, _ = vtuple(base)
    if major_release:
        computed = f"{major + 1}.0.0.0"
    elif re.search(r"^### (Added|Changed|Removed)", section, re.M):
        computed = f"{major}.{minor + 1}.0.0"
    elif re.search(r"^### Fixed", section, re.M):
        computed = f"{major}.{minor}.{build + 1}.0"
    else:
        return None
    if VERSION_RE.match(sol.version) and vtuple(sol.version) > vtuple(computed):
        return sol.version
    return computed


def all_solutions():
    found = []
    xmls = list(ROOT.glob("*/src/Other/Solution.xml")) + list(ROOT.glob("*/*/src/Other/Solution.xml"))  # core/, then <group>/<module>
    for xml in sorted(xmls, key=lambda p: p.as_posix().casefold()):
        folder = xml.parent.parent.parent
        if folder.parts[-2] == "test":
            continue
        found.append(Solution(folder))
    return found


def find(module):
    path = (ROOT / module).resolve()
    for s in all_solutions():
        if s.folder.resolve() == path or s.key == module or s.unique_name == module:
            return s
    raise SystemExit(f"No solution found for '{module}'. Use a folder such as core or workforce/hiring, or a unique name.")


def checks(sol, version=None):
    errors, warnings = [], []
    version = version or sol.version
    by_name = {s.unique_name: s for s in all_solutions()}

    if not VERSION_RE.match(version):
        errors.append(f"Version {version} isn't four numbers, such as 1.3.0.0.")
    last = sol.last_release()
    if last and VERSION_RE.match(version) and vtuple(version) <= vtuple(last):
        errors.append(f"Version {version} isn't above the last release, {last}.")

    section = sol.unreleased_section()
    if section is None:
        errors.append("CHANGELOG.md is missing or has no '## Unreleased' section.")
    elif not re.search(r"^- \S", section, re.M):
        errors.append("The changelog's Unreleased section has no entries.")
    if sol.changelog.exists() and f"## [{version}]" in sol.changelog.read_text(encoding="utf-8"):
        errors.append(f"The changelog already has a section for {version}.")

    dirty = run(["git", "status", "--porcelain", "--", sol.rel]).stdout.strip()
    if dirty:
        errors.append("The module has uncommitted changes:\n      " + "\n      ".join(dirty.splitlines()[:10]))

    my_layer, my_layer_name = sol.layer
    for name, needed in sorted(sol.requires.items()):
        dep = by_name.get(name)
        if not dep:
            errors.append(f"Requires {name} {needed}, which isn't a solution in this repository.")
            continue
        dep_layer, dep_layer_name = dep.layer
        if dep_layer >= my_layer:
            errors.append(f"Requires {dep.display_name}, but a {my_layer_name} solution can't depend on a {dep_layer_name} solution.")
        released = dep.released_versions()
        if not any(vtuple(r) >= vtuple(needed) for r in released):
            latest = released[-1] if released else "none"
            errors.append(f"Requires {dep.display_name} {needed} or later, which hasn't been released "
                          f"(latest release: {latest}). Release it first, or install a released version in the "
                          f"dev environment and sync again so the requirement matches.")
    if not shutil.which("gh"):
        warnings.append("The GitHub CLI (gh) isn't on PATH; publish will need it.")
    return errors, warnings


def report(sol, version, errors, warnings):
    print(f"{sol.display_name} ({sol.rel}) version {version}; last release: {sol.last_release() or 'none'}")
    for w in warnings:
        print(f"  warning: {w}")
    for e in errors:
        print(f"  error: {e}")
    if not errors:
        print("  ready to release")


def cmd_status(_):
    print(f"{'Solution':34} {'Layer':10} {'Version':10} {'Released':10} {'Next':10} Unreleased entries")
    for s in all_solutions():
        section = s.unreleased_section()
        entries = len(re.findall(r"^- \S", section or "", re.M))
        print(f"{s.short_name:34} {s.layer[1]:10} {s.version:10} {s.last_release() or '-':10} {(next_version(s) or '-') if entries else '-':10} {entries if section is not None else 'no changelog'}")


def cmd_check(args):
    sol = find(args.module)
    version = args.version or next_version(sol, args.major) or sol.version
    errors, warnings = checks(sol, version)
    report(sol, version, errors, warnings)
    return 1 if errors else 0


def release_notes(sol, version, section):
    by_name = {s.unique_name: s for s in all_solutions()}
    lines = [f"# {sol.display_name} {version}", "", section.strip(), ""]
    if sol.requires:
        lines += ["## Requires", ""]
        for name, needed in sorted(sol.requires.items()):
            dep = by_name.get(name)
            # Name the lowest release that meets the requirement, since the
            # required version may be a dev build nobody can download.
            if dep:
                meets = [r for r in dep.released_versions() if vtuple(r) >= vtuple(needed)]
                needed = meets[0] if meets else needed
            lines.append(f"- {dep.display_name if dep else name} {needed} or later")
        lines.append("")
    stem = sol.short_name.replace(" ", "-")
    lines += ["## Packages", "",
              f"- `App-Base-{stem}-Managed-v{version}.zip`: install this one in test and production environments.",
              f"- `App-Base-{stem}-v{version}.zip`: unmanaged, for development environments that customize the solution.",
              ""]
    return "\n".join(lines)


def cmd_prepare(args):
    sol = find(args.module)
    version = args.version or next_version(sol, args.major) or sol.version
    errors, warnings = checks(sol, version)
    report(sol, version, errors, warnings)
    if errors:
        return 1
    if VERSION_RE.match(sol.version) and vtuple(version) < vtuple(sol.version):
        print(f"  error: {version} is below Solution.xml's {sol.version}, which a dev environment may have installed.")
        return 1
    if version != sol.version:
        xml = sol.folder / "src" / "Other" / "Solution.xml"
        text = xml.read_text(encoding="utf-8-sig")
        xml.write_text(text.replace(f"<Version>{sol.version}</Version>", f"<Version>{version}</Version>", 1), encoding="utf-8-sig")
        print(f"Set Solution.xml version to {version}")

    raw = sol.changelog.read_text(encoding="utf-8")
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    section = sol.unreleased_section()
    today = datetime.date.today().isoformat()
    text = re.sub(r"^## Unreleased[ \t]*\n", f"## Unreleased\n\n## [{version}] - {today}\n", text, count=1, flags=re.M)
    sol.changelog.write_text(text.replace("\n", "\r\n") if crlf else text, encoding="utf-8", newline="")
    print(f"Stamped CHANGELOG.md with [{version}] - {today}")

    for d in ("bin", "obj"):
        shutil.rmtree(sol.folder / d, ignore_errors=True)
    build = run(["dotnet", "build", "-c", "Release", "-nologo", "-v", "q"], cwd=sol.folder, check=False)
    if build.returncode != 0 or "0 Error(s)" not in build.stdout:
        print(build.stdout[-3000:])
        raise SystemExit("Build failed; the changelog is stamped but nothing else changed. Revert it with git checkout.")
    project = next(sol.folder.glob("*.cdsproj")).stem
    out = RELEASES / sol.key / f"v{version}"
    out.mkdir(parents=True, exist_ok=True)
    stem = sol.short_name.replace(" ", "-")
    shutil.copy2(sol.folder / "bin" / "Release" / f"{project}.zip", out / f"App-Base-{stem}-v{version}.zip")
    shutil.copy2(sol.folder / "bin" / "Release" / f"{project}_managed.zip", out / f"App-Base-{stem}-Managed-v{version}.zip")
    (out / "release-notes.md").write_text(release_notes(sol, version, section), encoding="utf-8")
    run(["git", "add", "--", sol.rel + "/CHANGELOG.md", sol.rel + "/src/Other/Solution.xml"])
    print(f"Built packages and notes in {out.relative_to(ROOT).as_posix()}")
    print(f"Next: commit 'Release {sol.short_name} v{version}', push when the maintainer says so, then run publish.")
    return 0


def cmd_publish(args):
    sol = find(args.module)
    version = sol.version
    tag = f"{sol.key}/v{version}"
    out = RELEASES / sol.key / f"v{version}"
    notes = out / "release-notes.md"
    assets = sorted(out.glob("*.zip"))
    if not notes.exists() or len(assets) != 2:
        raise SystemExit(f"Run prepare first; {out.relative_to(ROOT).as_posix()} needs release-notes.md and two packages.")
    if run(["git", "status", "--porcelain", "--", sol.rel]).stdout.strip():
        raise SystemExit("The module has uncommitted changes; commit the release first.")
    if f"## [{version}]" not in sol.changelog.read_text(encoding="utf-8"):
        raise SystemExit(f"The changelog has no section for {version}; run prepare first.")
    ahead = run(["git", "rev-list", "--count", "@{u}..HEAD"], check=False)
    if ahead.returncode != 0 or ahead.stdout.strip() != "0":
        raise SystemExit("The current branch has commits that aren't pushed; push the release commit first.")
    if tag in run(["git", "tag", "--list", tag]).stdout.split():
        raise SystemExit(f"Tag {tag} already exists.")
    run(["git", "tag", "-a", tag, "-m", f"{sol.short_name} {version}"])
    run(["git", "push", "origin", tag])
    result = run(["gh", "release", "create", tag, "--title", f"{sol.short_name} {version}",
                  "--notes-file", str(notes), *map(str, assets)])
    print(result.stdout.strip())
    # The push to main built the docs site before the tag existed; deploy it again so it shows this release.
    site = run(["gh", "workflow", "run", "pages.yml", "--ref", "main"], check=False)
    if site.returncode == 0:
        print("Started the docs site deploy: gh run list --workflow pages.yml --limit 1")
    else:
        print("Couldn't start the docs site deploy; run: gh workflow run pages.yml --ref main")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status").set_defaults(func=cmd_status)
    for name, func in (("check", cmd_check), ("prepare", cmd_prepare)):
        p = sub.add_parser(name)
        p.add_argument("module")
        g = p.add_mutually_exclusive_group()
        g.add_argument("--version", help="release as this exact version")
        g.add_argument("--major", action="store_true", help="raise Major, for a public release")
        p.set_defaults(func=func)
    p = sub.add_parser("publish")
    p.add_argument("module")
    p.set_defaults(func=cmd_publish)
    args = parser.parse_args()
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
