"""Assemble and verify an offline PaperLens desktop release from a built checkout."""
import argparse
import hashlib
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

sys.dont_write_bytecode = True
from build_runtime import EXPECTED, file_hash, verify

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("skills/paper-data-audit")
ENGINE = ("bridge.py", "pdf_input.py", "materials.py", "catalog.py")
REQUIRED = {
    "SKILL.md", "start.cmd", "requirements.txt", "agents/openai.yaml",
    "examples/check.csv", "examples/batch/series.csv",
    "references/method.md", "references/pairing.md", "references/run.md",
    "references/video-cases.md",
    *("scripts/" + name + ".py" for name in (
        "audit", "check_examples", "collect", "count_range", "evidence", "models",
        "numeric", "patterns", "pictures", "report", "selftest", "start"
    )),
}


def source_files():
    """Only approved first-party paths and the complete locked runtime may ship."""
    files = {
        "PaperLens.exe": ROOT / "PaperLens.exe",
        "先读我.txt": ROOT / "docs/快速上手.txt",
        "示例/demo.pdf": ROOT / "docs/demo.pdf",
        "package/THIRD_PARTY.md": ROOT / "package/THIRD_PARTY.md",
    }
    for name in ENGINE:
        files["engine/" + name] = ROOT / "engine" / name

    folder = ROOT / SKILL
    entries = REQUIRED.copy()
    for path in folder.rglob("*"):
        rel = path.relative_to(folder)
        if any(part.startswith(".") or part == "__pycache__" for part in rel.parts):
            continue
        if len(rel.parts) > 1 and rel.parts[0] not in {"references", "scripts", "agents", "examples"}:
            continue
        if path.is_file() and path.suffix.lower() in {".py", ".md"}:
            entries.add(rel.as_posix())
    for name in sorted(entries):
        files[(SKILL / name).as_posix()] = folder / name

    for path in (ROOT / "runtime").rglob("*"):
        if path.is_file():
            files[path.relative_to(ROOT).as_posix()] = path
    for label, path in files.items():
        if not path.is_file() or path.is_symlink() or path.resolve() != path:
            raise ValueError(f"Missing or redirected input: {label}")
    return files


def check_asset(name, data):
    if name.startswith("runtime/"):
        return
    if name == "PaperLens.exe" and not data.startswith(b"MZ"):
        raise ValueError("Invalid PaperLens.exe")
    if name == "示例/demo.pdf" and not data.startswith(b"%PDF-"):
        raise ValueError("Invalid bundled demo PDF")
    if name == "先读我.txt" and not data.strip():
        raise ValueError("Missing quick start text")
    for base in (ROOT, Path.home()):
        for token in (str(base), base.as_posix(), str(base).replace("\\", "\\\\")):
            if token.encode("utf-8") in data or token.encode("utf-16-le") in data:
                raise ValueError(f"Local build path found in {name}")


def assemble(output):
    if output.suffix.lower() != ".zip":
        raise ValueError("--out must be a ZIP file")
    if any(output.is_relative_to(ROOT / base) for base in ("runtime", "skills", "engine")):
        raise ValueError("Keep the ZIP outside the runtime, skills and engine directories")
    files = source_files()
    verify(ROOT / "runtime")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent, prefix="paperlens-") as tmp:
        stage = Path(tmp) / "archive.zip"
        with ZipFile(stage, "w") as archive:
            for name, path in sorted(files.items()):
                data = path.read_bytes()
                check_asset(name, data)
                # Archive names, timestamps and attributes are independent of the build PC.
                info = ZipInfo("PaperLens/" + name, date_time=(2020, 1, 1, 0, 0, 0))
                info.create_system = 0
                info.external_attr = 0x20
                archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=6)
        runtime_hash = hashlib.sha256()
        with ZipFile(stage) as archive:
            if archive.namelist() != ["PaperLens/" + name for name in sorted(files)]:
                raise ValueError("Archive entry list differs from source manifest")
            for name, path in sorted(files.items()):
                with archive.open("PaperLens/" + name) as entry:
                    digest = hashlib.file_digest(entry, "sha256").hexdigest()
                if digest != file_hash(path):
                    raise ValueError(f"Source or archive changed during packaging: {name}")
                if name.startswith("runtime/"):
                    rel = name.removeprefix("runtime/")
                    runtime_hash.update(f"{digest}  {rel}\n".encode())
        if runtime_hash.hexdigest() != EXPECTED:
            raise ValueError("Runtime files changed while the release was being assembled")
        stage.replace(output)
    print(f"Verified {len(files)} entries, {output.stat().st_size} bytes")
    print(f"{file_hash(output)}  {output.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path, help="Path to the finished ZIP")
    args = parser.parse_args()
    assemble(args.out.absolute().resolve())
