# Streamarr website

[streamarr.luebke.dev](https://streamarr.luebke.dev/) runs on GitHub Pages. Vue and Quasar render the product pages at build time. The [Streamarr project](https://github.com/luebke-dev/streamarr) supplies guides, screenshots and Compose files. The hosted Link backend is independent of this website.

## Local preview

Use Node 22, Yarn Classic, Python 3.11+, uv, the authenticated GitHub CLI and Cosign 3.
Check out Streamarr next to this directory or set `STREAMARR_ROOT` to its path.

```sh
yarn install --frozen-lockfile
./build.sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory site
```

The build takes the Linux commands from the first Bash block under **Get started** in the Streamarr README. Edit that block to change the commands shown and copied on the homepage.

## Installer and client downloads

The website follows the Streamarr beta channel, including its final release. Each build selects the highest published CalVer, checks the signature on its checksum list against the release workflow and tag, and verifies all six installation files. The hosted `streamarr.sh` is the original release asset. The Linux instructions and client links show the same version. Missing files, invalid signatures or inconsistent image pins stop the build.

Pull requests build without deploying. After publishing a Streamarr release, run the **Website** workflow on `main` to refresh GitHub Pages. A push to `main` also refreshes the site. Check `https://streamarr.luebke.dev/streamarr.version` and compare the file served by `https://get.streamarr.luebke.dev/` with the signed release.
