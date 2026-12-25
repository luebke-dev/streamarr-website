"""Publish the signed Linux installation files from a single Streamarr release."""

import hashlib
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.release.images import IMAGES, ISSUER, MANIFEST
from tools.release.version import CALVER, parse

REPO = "luebke-dev/streamarr"
COMPOSE = ("compose.yaml", "runner.yaml", "gaming.yaml", "runner-gaming.yaml")
ASSETS = ("streamarr.sh", "streamarr.env.example", *COMPOSE)


def newest(tags):
    # GitHub's /releases/latest omits betas. Follow the project beta channel,
    # including its final release, even when an older line gets a later patch.
    versions = [t[1:] for t in tags if t.startswith("v") and CALVER.fullmatch(t[1:])]
    if not versions:
        raise ValueError("No published Streamarr release")
    return max(versions, key=parse)


def download(folder):
    tags = subprocess.check_output(
        [
            "gh",
            "api",
            "--paginate",
            f"repos/{REPO}/releases?per_page=100",
            "--jq",
            ".[] | select(.draft == false) | .tag_name",
        ],
        text=True,
    )
    version = newest(tags.splitlines())
    tag = f"v{version}"
    files = (*ASSETS, "SHA256SUMS", "SHA256SUMS.sigstore.json")
    subprocess.run(
        [
            "gh",
            "release",
            "download",
            tag,
            "--repo",
            REPO,
            "--dir",
            folder,
            *(arg for name in files for arg in ("--pattern", name)),
        ],
        check=True,
    )
    subprocess.run(
        [
            "cosign",
            "verify-blob",
            "--bundle",
            "SHA256SUMS.sigstore.json",
            "--certificate-identity",
            f"https://github.com/{REPO}/.github/workflows/images.yml@refs/tags/{tag}",
            "--certificate-oidc-issuer",
            ISSUER,
            "SHA256SUMS",
        ],
        cwd=folder,
        check=True,
    )
    return version


def stage(folder, site, version):
    # Require a signed checksum for every file we ship. Other entries cover apps.
    sums = (folder / "SHA256SUMS").read_text().splitlines()
    for name in ASSETS:
        digest = hashlib.sha256((folder / name).read_bytes()).hexdigest()
        if f"{digest}  {name}" not in sums:
            raise ValueError(f"Missing or incorrect release checksum for {name}")

    script = (folder / "streamarr.sh").read_bytes()
    for name in COMPOSE:
        content = (folder / name).read_bytes()
        if not content or content not in script:
            raise ValueError(f"Installer does not include the published {name}")

    pins = {}
    for kind, ref in re.findall(
        r"/streamarr-([\w-]+):\$\{IMAGE_TAG:-([^}]+)}", script.decode()
    ):
        tag, _, digest = ref.partition("@")
        if (
            tag != version
            or not MANIFEST.fullmatch(digest)
            or pins.setdefault(kind, digest) != digest
        ):
            raise ValueError(f"Unexpected image pin for {kind} in Streamarr {version}")
    if set(pins) != set(IMAGES):
        raise ValueError("Incomplete Streamarr image set")
    subprocess.run(["bash", "-n", folder / "streamarr.sh"], check=True)
    for name in ASSETS:
        shutil.copyfile(folder / name, site / name)
    (site / "streamarr.sh.sha256").write_text(
        f"{hashlib.sha256(script).hexdigest()}  streamarr.sh\n"
    )
    (site / "streamarr.version").write_text(version + "\n")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        release = download(folder)
        stage(folder, Path("site"), release)
        print(f"Verified installer and Compose files for Streamarr {release}")
