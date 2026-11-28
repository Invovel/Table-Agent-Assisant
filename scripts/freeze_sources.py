"""Download and verify the original material used for the Rev D work."""

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import hashlib
from http.client import IncompleteRead
import io
import json
from pathlib import Path
import re
import urllib.request
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "docs/StackChan_K151_Codex_Handoff_RevD.md"
FIELDS = "id,url,local_path,commit_or_rev,sha256,license,status,notes".split(",")
LOCAL = {
    "M13": ("m5stack/StackChan", "main", "StackChan-main", "firmware/CMakeLists.txt"),
    "D01-LOCAL": ("stack-chan/stack-chan", "develop", "stack-chan-develop", "schematics/m5-pantilt/m5-pantilt.kicad_pcb"),
    "D02": ("HeliosH/stackchan-diy-guide", "main", "stackchan-diy-guide-main", "pcb/m5-pantilt-v1.0/m5-pantilt.kicad_pcb"),
}
ARCHIVES = {
    "M14": ("m5stack/StackChan-BSP", "main", "references/m5stack/StackChan-BSP"),
    "M15-UNIFIED": ("m5stack/M5Unified", "master", "references/m5stack/M5Unified"),
    "M15-GFX": ("m5stack/M5GFX", "master", "references/m5stack/M5GFX"),
    "M17": ("m5stack/M5IOE1", "main", "references/m5stack/M5IOE1"),
    "D01": ("stack-chan/stack-chan", "v1.1.0", "references/community/stack-chan-v1.1.0"),
}
PDF_MIRRORS = {
    "E06": "https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7132/497_vl53l5cx.pdf",
}


def request(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": "Table-Agent-RevD"})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read()


def github(repo, path=""):
    return json.loads(request(f"https://api.github.com/repos/{repo}{path}"))


def row(source, url, path="", revision="", data=None, license_name="", status="INDEXED", notes=""):
    return dict(zip(FIELDS, (source, url, str(path).replace("\\", "/"), revision,
                            hashlib.sha256(data).hexdigest() if data is not None else "",
                            license_name, status, notes)))


def write_original(path, data):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if target.read_bytes() != data:
            raise ValueError(f"Existing reference differs: {path}")
    else:
        target.write_bytes(data)


def revision(repo, ref):
    return github(repo, f"/commits/{ref}")["sha"]


def repo_license(repo):
    license_info = github(repo).get("license") or {}
    return license_info.get("spdx_id") or "REVIEW_PER_FILE"


def tag_subset(repo, sha, path):
    folder = "schematics/m5-pantilt"
    selected = []
    for directory in (folder, f"{folder}/m5-pantilt.pretty"):
        entries = github(repo, f"/contents/{directory}?ref={sha}")
        selected.extend(item for item in entries if item["type"] == "file" and
                        item["path"].endswith((".kicad_pro", ".kicad_pcb", ".kicad_sch", ".kicad_mod", ".lib", "lib-table")))
    for filename in ("LICENSE", "README.md"):
        selected.append(github(repo, f"/contents/{filename}?ref={sha}"))
    if not selected:
        raise ValueError("No expected v1.1.0 files in the tag tree")
    for item in selected:
        data = request(f"https://raw.githubusercontent.com/{repo}/{sha}/{item['path']}")
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if blob != item["sha"]:
            raise ValueError(f"Blob identity mismatch for {item['path']}")
        write_original(Path(path) / item["path"], data)
    return selected


def repo_source(source, repo, ref, path, proof=None):
    url = f"https://github.com/{repo}"
    try:
        sha = revision(repo, ref)
        license_name = repo_license(repo)
        if proof:
            local = (ROOT / path / proof).read_bytes()
            remote = request(f"https://raw.githubusercontent.com/{repo}/{sha}/{proof}")
            result = "MATCH" if local == remote else "DIFFERENT"
            tree = github(repo, f"/git/trees/{sha}?recursive=1")
            if not tree.get("truncated"):
                blobs = [item for item in tree["tree"] if item["type"] == "blob"]
                mismatches = []
                for item in blobs:
                    candidate = ROOT / path / item["path"]
                    if not candidate.is_file() or candidate.stat().st_size != item["size"]:
                        mismatches.append(item["path"])
                        continue
                    data = candidate.read_bytes()
                    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
                    if blob != item["sha"]:
                        mismatches.append(item["path"])
                if not mismatches:
                    return row(source, url, path, sha, license_name=license_name, status="LOCAL_VERIFIED",
                               notes=f"All {len(blobs)} regular Git blobs match the pinned commit.")
                return row(source, url, path, license_name=license_name, status="LOCAL_SNAPSHOT",
                           notes=f"Anchor {result}; {len(mismatches)} of {len(blobs)} blobs differ or are absent vs {sha}; "
                                 f"examples: {', '.join(mismatches[:5])}.")
            return row(source, url, path, license_name=license_name, status="LOCAL_SNAPSHOT",
                       notes=f"No local Git metadata. Anchor {proof} {result} vs {sha}; full snapshot revision unproven.")

        archive_url = f"https://codeload.github.com/{repo}/zip/{sha}"
        try:
            data = request(archive_url, timeout=60)
        except (OSError, IncompleteRead):
            if source != "D01":
                data = request(f"{archive_url}?rev={sha[:12]}", timeout=45)
            else:
                selected = tag_subset(repo, sha, path)
                return row(source, url, path, sha, license_name=license_name, status="PARTIAL",
                           notes=f"Full ZIP transfer failed. {len(selected)} exact tag files verified by Git blob.")
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            if bad_file := archive.testzip():
                raise ValueError(f"Bad archive entry: {bad_file}")
            for entry in archive.infolist():
                relative = Path(*Path(entry.filename).parts[1:])
                if entry.is_dir():
                    continue
                if relative.is_absolute() or ".." in relative.parts:
                    raise ValueError(f"Unsafe archive entry: {entry.filename}")
                write_original(Path(path) / relative, archive.read(entry))
        return row(source, archive_url, path, sha, data, license_name, "ARCHIVED", f"ZIP integrity verified. Ref: {ref}.")
    except Exception as exc:
        return row(source, url, path, status="LOCAL_SNAPSHOT" if proof else "MISSING", notes=str(exc))


def hardware_source():
    repo = "m5stack/M5_Hardware"
    folder = "Products/K151_StackChan/Structures"
    url = f"https://github.com/{repo}/tree/master/{folder}"
    try:
        sha = revision(repo, "master")
        license_name = repo_license(repo)
        results = []
        structure = github(repo, f"/contents/{folder}?ref={sha}")
        for item in structure:
            if not item["name"].lower().endswith(".stl"):
                continue
            path = f"references/m5stack/Structures/{item['name']}"
            data = request(item["download_url"])
            git_blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
            if git_blob != item["sha"]:
                raise ValueError(f"Blob identity mismatch for {item['name']}")
            write_original(path, data)
            results.append(row(f"M12-{len(results) + 1:02}", item["download_url"], path, sha, data,
                               license_name, "ARCHIVED", "Official K151 geometry; Git blob verified."))
        return [row("M12", url, "references/m5stack/Structures", sha, license_name=license_name,
                    status="ARCHIVED", notes=f"{len(results)} original K151 STL files.")] + results
    except Exception as exc:
        return [row("M12", url, status="MISSING", notes=str(exc))]


def document_source(source, url):
    if url.endswith(".pdf"):
        category = "m5stack/schematics" if source.startswith("M") else "components" if source.startswith("E") else "hub"
        filename = url.rsplit("/", 1)[-1]
        path = f"references/{category}/{filename}"
    elif source in {"M01", "M02", "M03", "M16", "M18"}:
        path = f"references/m5stack/product/{source}.html"
    else:
        return row(source, url, notes="Reference index only; source acquisition or detailed review pending.")
    try:
        acquired_url = url
        try:
            data = request(url)
        except OSError:
            acquired_url = PDF_MIRRORS.get(source, url)
            data = request(acquired_url)
        if path.endswith(".pdf"):
            if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-8192:]:
                raise ValueError("Response is not a complete PDF")
            pages = len(re.findall(rb"/Type\s*/Page\b", data))
            note = f"PDF signature checked. Page objects: {pages or 'unknown'}."
        else:
            if not re.search(rb"<html\b", data, re.I):
                raise ValueError("Response is not HTML")
            note = "Official web document snapshot."
        write_original(path, data)
        if acquired_url != url:
            note += f" Manufacturer PDF mirror; canonical URL: {url}"
        retrieved = datetime.now(timezone(timedelta(hours=8))).date().isoformat()
        return row(source, acquired_url, path, f"{retrieved} retrieval", data, "REVIEW_PER_FILE", "ARCHIVED", note)
    except Exception as exc:
        return row(source, url, path, status="MISSING", notes=str(exc))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", action="store_true", help="Also acquire the full community v1.1.0 archive")
    args = parser.parse_args()
    spec_bytes = SPEC.read_bytes()
    section = spec_bytes.decode("utf-8-sig").split("## 2. 原始资料清单", 1)[1].split("## 3. Core", 1)[0]
    specs = dict(re.findall(r"^\| ([MDEH]\d+) \| (https?://[^ |]+)", section, re.M))
    jobs = []
    with ThreadPoolExecutor(max_workers=10) as pool:
        jobs.extend(pool.submit(repo_source, source, *spec) for source, spec in LOCAL.items())
        for source, spec in ARCHIVES.items():
            if source != "D01" or args.tag:
                jobs.append(pool.submit(repo_source, source, *spec))
        jobs.extend(pool.submit(document_source, source, url) for source, url in specs.items()
                    if source not in LOCAL and source not in ARCHIVES and source != "M12")
        hardware = pool.submit(hardware_source)
        rows = [job.result() for job in jobs]
        rows.extend(hardware.result())
    if not args.tag:
        rows.append(row("D01", specs["D01"], status="MISSING", notes="Exact tag acquisition deferred; local develop snapshot separately indexed."))
    rows.append(row("REV-D", "", SPEC.relative_to(ROOT), "Rev D 2026-11-28", spec_bytes,
                    "PROJECT_SPEC", "ARCHIVED", "User-supplied normative snapshot."))
    with (ROOT / "docs/source_manifest.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, FIELDS)
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda item: item["id"]))
    for item in sorted(rows, key=lambda item: item["id"]):
        if item["status"] != "INDEXED":
            print(item["id"], item["status"], item["notes"])


if __name__ == "__main__":
    main()
