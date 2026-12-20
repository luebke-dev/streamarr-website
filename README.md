# Streamarr website

[streamarr.luebke.dev](https://streamarr.luebke.dev/) runs on GitHub Pages. Vue and Quasar render the product pages at build time. The [Streamarr project](https://github.com/luebke-dev/streamarr) supplies guides, screenshots and Compose files. The hosted Link backend is independent of this website.

## Local preview

Use Node 22, Yarn Classic, Python 3 and uv. Check out Streamarr next to this directory or set STREAMARR_ROOT to its path.

```sh
yarn install --frozen-lockfile
./build.sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory site
```

The build takes the Linux commands from the first Bash block under **Get started** in the Streamarr README. Edit that block to change the commands shown and copied on the homepage.

The build combines the guides and installation files with the product pages, checks sharing metadata and writes the result to site/. Pull requests build without deploying. Push to main or run the Website workflow on main to publish the current site and refresh its Streamarr content.
