import hashlib
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import installer


class InstallerTest(unittest.TestCase):
    version = "2026.12.0-beta.4"
    images = {"backend", "frontend", "coordinator", "torrent", "usenet", "retro"}

    def test_pins_follow_the_signed_release_not_extra_runners_on_main(self):
        source = (
            f"raise RuntimeError('must never execute')\nIMAGES = {tuple(self.images)!r}"
        )
        with patch("installer.subprocess.check_output", return_value=source) as run:
            self.assertEqual(installer.release_images(self.version), self.images)
            self.assertTrue(run.call_args.args[0][-1].endswith(f"?ref=v{self.version}"))
        self.bundle(self.version)
        with self.assertRaises(ValueError):
            installer.stage(self.root, self.site, self.version, self.images | {"ps5"})
        with self.assertRaises(ValueError):
            installer.stage(self.root, self.site, self.version, self.images - {"retro"})

    def test_build_parent_needs_no_pin_but_every_runner_still_does(self):
        self.bundle(self.version)
        published = self.images | {"runner-base"}
        installer.stage(self.root, self.site, self.version, published)
        with self.assertRaisesRegex(ValueError, "Incomplete Streamarr image set"):
            installer.stage(self.root, self.site, self.version, published | {"runner-wine"})

    def test_no_missing_or_executable_image_list(self):
        for source in ("", "IMAGES = ()", "IMAGES = list()", "IMAGES = ('a', 'a')"):
            with patch("installer.subprocess.check_output", return_value=source):
                with self.assertRaises(ValueError):
                    installer.release_images(self.version)

    def test_calendar_order_includes_betas_and_final_releases(self):
        tags = [
            "v2026.12.0-beta.10",
            "v2026.12.0-beta.9",
            "v2026.9.9",
            "desktop-preview-99",
        ]
        self.assertEqual(installer.newest(tags), "2026.12.0-beta.10")
        self.assertEqual(installer.newest([*tags, "v2026.12.0"]), "2026.12.0")
        with self.assertRaises(ValueError):
            installer.newest(["v1", "nightly"])

    def test_signature_is_bound_to_the_release_and_required(self):
        with (
            patch("installer.subprocess.check_output", return_value=f"v{self.version}"),
            patch(
                "installer.subprocess.run",
                side_effect=[None, subprocess.CalledProcessError(1, "cosign")],
            ) as run,
        ):
            with self.assertRaises(subprocess.CalledProcessError):
                installer.download(Path("."))
            command = run.call_args.args[0]
            self.assertIn(
                f"https://github.com/{installer.REPO}/.github/workflows/images.yml@refs/tags/v{self.version}",
                command,
            )
            self.assertTrue(run.call_args.kwargs["check"])

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.site = self.root / "site"
        self.site.mkdir()

    def bundle(self, pin):
        for name in installer.ASSETS:
            (self.root / name).write_text(f"# {name}\n")
        with (self.root / "compose.yaml").open("a") as out:
            for kind in sorted(self.images):
                out.write(
                    f"# /streamarr-{kind}:${{IMAGE_TAG:-{pin}@sha256:{'a' * 64}}}\n"
                )
        content = b"".join(
            (self.root / name).read_bytes() for name in installer.COMPOSE
        )
        (self.root / "streamarr.sh").write_bytes(b"#!/bin/bash\n" + content)
        self.checksums()

    def checksums(self, skip=None):
        with (self.root / "SHA256SUMS").open("w") as out:
            for name in installer.ASSETS:
                if name != skip:
                    digest = hashlib.sha256((self.root / name).read_bytes()).hexdigest()
                    out.write(f"{digest}  {name}\n")

    def test_preserves_release_bytes(self):
        self.bundle(self.version)
        installer.stage(self.root, self.site, self.version, self.images)
        for name in installer.ASSETS:
            self.assertEqual(
                (self.site / name).read_bytes(), (self.root / name).read_bytes()
            )
        self.assertEqual(
            (self.site / "streamarr.version").read_text().strip(), self.version
        )

    def test_bad_release_never_replaces_the_installer(self):
        for error in ("stale", "tampered", "missing", "inconsistent"):
            with self.subTest(error=error):
                self.bundle("sha-old" if error == "stale" else self.version)
                if error == "missing":
                    self.checksums(skip="runner.yaml")
                if error in ("tampered", "inconsistent"):
                    (self.root / "runner.yaml").write_text("# wrong runner\n")
                    if error == "inconsistent":
                        self.checksums()
                with self.assertRaises(ValueError):
                    installer.stage(self.root, self.site, self.version, self.images)
                self.assertEqual(list(self.site.iterdir()), [])
