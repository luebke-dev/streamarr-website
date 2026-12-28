// Static Quasar storefront. All routes render without JavaScript and hydrate independently of the media client.
import { execFileSync } from 'node:child_process'
import { build, createServer } from 'vite'
import vue from '@vitejs/plugin-vue'
import { quasar } from '@quasar/vite-plugin'
import { renderToString } from 'vue/server-renderer'
import { gzipSync } from 'node:zlib'
import { copyFile, mkdir, writeFile, readFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { resolve } from 'node:path'
import { slogan } from './brand.js'

const root = fileURLToPath(new URL('.', import.meta.url))
const out = resolve(root, '../site')
const base = 'https://streamarr.luebke.dev/'
const repository = 'luebke-dev/streamarr'
const github = `https://github.com/${repository}`
const version = (await readFile(resolve(out, 'streamarr.version'), 'utf8')).trim()
const release = `${github}/releases/tag/v${version}`
// One snapshot for both the static pages and their hydrated navigation.
async function getStars() {
  const supplied = process.env.STREAMARR_GITHUB_STARS
  if (/^\d+$/.test(supplied) && Number.isSafeInteger(Number(supplied))) return Number(supplied)
  try {
    const response = await fetch(`https://api.github.com/repos/${repository}`, {
      headers: { Accept: 'application/vnd.github+json', 'User-Agent': 'streamarr-website' },
      signal: AbortSignal.timeout(4000),
    })
    if (response.ok) {
      const { stargazers_count: count } = await response.json()
      if (Number.isSafeInteger(count) && count >= 0) return count
    }
  } catch {
    // The site and its GitHub link also work when building offline.
  }
  console.warn('GitHub star count unavailable, building with a plain repository link')
  return null
}
const stars = await getStars()
const core = process.env.STREAMARR_ROOT || resolve(root, '../../streamarr')
const games = JSON.parse(
  execFileSync('python3', ['-I', '-B', resolve(root, 'games.py'), core], { encoding: 'utf8' }),
)
const guide = resolve(core, 'docs/docs/getting-started/installation.md')
const installation = (await readFile(guide, 'utf8')).replaceAll('\r\n', '\n')
const guidedSetup = installation.split(/^## Guided setup$/m)[1]?.split(/^##+ /m)[0]
const installCommands = guidedSetup?.match(/^```bash\n([\s\S]+?)\n```$/m)?.[1]
if (!installCommands)
  throw new Error('Missing Bash commands in the Guided setup section of ' + guide)
const image = base + 'assets/social-preview.png'
const imageAlt = 'Streamarr home screen with Family Guy and a row of games and episodes to resume'
const routes = [
  {
    path: '',
    title: 'Streamarr · Self-hosted media server and game streaming',
    description:
      'Stream movies, TV, music, books and games from your own server. Download on demand, host a party or use Couch Play for up to four players.',
  },
  {
    path: 'apps/',
    title: 'Streamarr Apps · Browser, Android and desktop',
    description:
      'Use Streamarr in your browser or download a signed Android APK or a desktop installer for Linux or Windows. Choose your app and connect to your own server.',
  },
  {
    path: 'link/',
    title: 'Streamarr Link',
    description:
      'Sign in to Streamarr apps by QR code with Easy Login, stream media and games away from home and back up your settings. Link is free throughout the pilot.',
  },
]
const config = () => ({
  root,
  configFile: false,
  publicDir: false,
  define: {
    __STREAMARR_GAMES__: JSON.stringify(games),
    __STREAMARR_INSTALL__: JSON.stringify(installCommands),
    __STREAMARR_GITHUB__: JSON.stringify({ url: github, stars, version, release }),
  },
  plugins: [vue({ template: { transformAssetUrls: false } })],
})
const bundle = await build({
  ...config(),
  plugins: [...config().plugins, quasar({ sassVariables: false })],
  build: {
    outDir: out,
    emptyOutDir: false,
    assetsDir: 'product',
    cssCodeSplit: false,
    rollupOptions: { input: resolve(root, 'app.js') },
  },
})
const script = bundle.output.find((item) => item.isEntry).fileName
const style = bundle.output.find((item) => item.fileName.endsWith('.css')).fileName
const renderer = await createServer({
  ...config(),
  server: { middlewareMode: true, hmr: false, watch: null },
  optimizeDeps: { noDiscovery: true },
})
try {
  const { app } = await renderer.ssrLoadModule('/app.js')
  for (const { path, title, description } of routes) {
    const ctx = { req: { headers: {} } }
    const page = path.split('/')[0] || 'home'
    const html = await renderToString(app(page, ctx), ctx)
    const prefix = path ? '../' : './'
    const url = base + path
    const schema = {
      '@context': 'https://schema.org',
      '@graph': [
        { '@type': 'WebSite', name: 'Streamarr', url: base },
        {
          '@type': 'SoftwareApplication',
          name: 'Streamarr',
          url: base,
          description,
          applicationCategory: 'MultimediaApplication',
          operatingSystem: 'Linux',
          installUrl: base + 'getting-started/installation/',
          image,
          screenshot: [
            'home',
            'player',
            'music',
            'music-player',
            'books',
            'epub',
            'couch-local',
            'couch-split',
            'couch-phone',
          ].map((file) => base + 'assets/screenshots/' + file + '.jpg'),
          sameAs: github,
          featureList: [
            'Media streaming',
            'Music library, playback queue and synchronized lyrics',
            'Chapter markers, scene previews and intro skipping',
            'EPUB reader with synced reading progress',
            'Simultaneous game streams',
            'On-demand downloads',
            'Library automation',
            'Home Assistant media players with artwork, music queues, playback transfers and game controls',
            'Synchronized watch parties and shared game controllers',
            'Couch Play with up to four controllers or four independent game streams',
            'Phone controllers for Couch Play via a browser link or the Android app',
            'PC and console game release search through configured indexers',
            'Direct HDR playback and HDR to SDR tone mapping for H.264',
            'Offline video, music and books on Android and desktop',
          ],
        },
      ],
    }
    const sharingTitle = page === 'home' ? `Streamarr · ${slogan}` : title
    const tags = {
      'og:title': sharingTitle,
      'og:description': description,
      'og:url': url,
      'og:type': 'website',
      'og:locale': 'en_US',
      'og:site_name': 'Streamarr',
      'og:image': image,
      'og:image:width': '1280',
      'og:image:height': '640',
      'og:image:type': 'image/png',
      'og:image:alt': imageAlt,
      'twitter:title': sharingTitle,
      'twitter:description': description,
      'twitter:image': image,
      'twitter:card': 'summary_large_image',
      'twitter:image:alt': imageAlt,
      description,
      robots: 'max-image-preview:large',
    }
    await mkdir(resolve(out, path), { recursive: true })
    await writeFile(
      resolve(out, path, 'index.html'),
      `<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title}</title>
<link rel="canonical" href="${url}">
<link rel="icon" href="${prefix}assets/favicon.ico">
${Object.entries(tags)
  .map(([k, v]) => `<meta ${k.startsWith('og:') ? 'property' : 'name'}="${k}" content="${v}">`)
  .join('\n')}
${page !== 'home' ? '' : `<script type="application/ld+json">${JSON.stringify(schema)}</script>`}
<link rel="stylesheet" href="${prefix}${style}">
<script type="module" src="${prefix}${script}"></script>
</head><body data-page="${page}" class="${page}-page"><div id="site">${html}</div></body></html>`,
    )
  }
} finally {
  await renderer.close()
}

const map = resolve(out, 'sitemap.xml')
let xml = await readFile(map, 'utf8')
for (const { path } of routes) {
  const loc = `<loc>${base}${path}</loc>`
  if (!xml.includes(loc)) xml = xml.replace('</urlset>', `  <url>${loc}</url>\n</urlset>`)
}
await writeFile(map, xml)
await writeFile(map + '.gz', gzipSync(xml))

// The public Play privacy and account removal page is self-contained.
await mkdir(resolve(out, 'android-privacy'), { recursive: true })
await copyFile(resolve(root, 'android-privacy.html'), resolve(out, 'android-privacy/index.html'))

// Only inject into published pages, including the guides. Skip errors and previews.
await copyFile(resolve(root, 'analytics.js'), resolve(out, 'assets/analytics.js'))
const counter = '<script defer src="/assets/analytics.js"></script>'
for (const [, url] of xml.matchAll(/<loc>([^<]+)<\/loc>/g)) {
  if (!url.startsWith(base)) continue
  const path = resolve(out, '.' + new URL(url).pathname, 'index.html')
  const html = await readFile(path, 'utf8')
  if (!html.includes(counter)) await writeFile(path, html.replace('</head>', counter + '</head>'))
}
