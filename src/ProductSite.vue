<template>
  <a class="skip" href="#content">Skip to content</a>
  <header ref="header" @keydown.esc="dismiss" @focusout="leave">
    <div class="bar" @click="follow">
      <a class="brand" :href="root"
        ><img :src="root + 'assets/logo.png'" width="38" height="38" alt="" />Streamarr</a
      >
      <nav aria-label="Main">
        <details ref="features" @toggle="expanded = $event.target.open">
          <summary aria-controls="destinations">
            <span class="wide">Features <QIcon :name="mdiChevronDown" /></span>
            <span class="compact"
              ><QIcon :name="expanded ? mdiClose : mdiMenu" /><span class="sr-only"
                >Menu</span
              ></span
            >
          </summary>
          <div class="destinations" id="destinations">
            <a
              v-for="[anchor, title, icon] in sections"
              :key="anchor"
              :href="root + '#' + anchor"
              :aria-current="page === 'home' && active === anchor ? 'location' : undefined"
            >
              <QIcon :name="icon" />{{ title }}
            </a>
            <div class="compact extra">
              <a :href="root" :aria-current="page === 'home' ? 'page' : undefined">Home</a>
              <a :href="root + 'apps/'" :aria-current="page === 'apps' ? 'page' : undefined"
                >Apps</a
              >
              <a :href="root + 'link/'" :aria-current="page === 'link' ? 'page' : undefined"
                >Link</a
              >
              <a class="link-login" :href="linkAccount">
                <QIcon :name="mdiLogin" aria-hidden="true" />Link login
              </a>
              <a :href="root + 'docs/'">Documentation</a>
              <a :href="discord">Discord ↗</a>
            </div>
          </div>
        </details>
        <a class="wide" :href="root + 'apps/'" :aria-current="page === 'apps' ? 'page' : undefined"
          >Apps</a
        >
        <a class="wide" :href="root + 'docs/'">Docs</a>
        <a class="wide" :href="root + 'link/'" :aria-current="page === 'link' ? 'page' : undefined"
          >Link</a
        >
        <a class="wide link-login" :href="linkAccount">
          <QIcon :name="mdiLogin" aria-hidden="true" />Link login
        </a>
      </nav>
      <div class="tools">
        <a class="wide" :href="discord">Discord ↗</a>
        <a class="repository" :href="repo" :aria-label="repoLabel" :title="repoLabel">
          <QIcon class="github-icon" :name="mdiGithub" />
          <span class="github-name">GitHub</span>
          <span v-if="stars !== null" class="stars">
            <QIcon :name="mdiStar" />{{ starCount }}
          </span>
        </a>
        <a class="install" :href="root + '#install'"
          ><span>Install<span class="server-label"> server</span></span></a
        >
      </div>
    </div>
  </header>
  <aside class="content-notice" aria-label="Content and services">
    <div>
      <QIcon :name="mdiInformationOutline" aria-hidden="true" />
      <span>
        <strong>Bring your own content.</strong> No media, games, indexers or subscriptions are included.
      </span>
    </div>
  </aside>
  <div class="waves" aria-hidden="true">
    <svg viewBox="0 0 1600 700" preserveAspectRatio="none">
      <defs>
        <linearGradient id="tide">
          <stop stop-color="#2168ff" stop-opacity="0" />
          <stop offset=".43" stop-color="#19c9ff" />
          <stop offset=".72" stop-color="#5360ff" />
          <stop offset="1" stop-color="#a265ff" />
        </linearGradient>
      </defs>
      <path
        v-for="i in 31"
        :key="i"
        :d="`M0 ${515 + i * 3} C480 ${850 - i * 11} 600 ${260 + i * 12} 965 ${395 + i * 5} S1370 ${400 + i * 9} 1660 ${16 + i * 7}`"
        fill="none"
        stroke="url(#tide)"
        stroke-width="1"
        :opacity="0.46 - i * 0.013"
      />
    </svg>
  </div>
  <Link v-if="page === 'link'" />
  <Apps v-else-if="page === 'apps'" />
  <Home v-else />
  <footer>
    <div class="signature">
      <a class="brand" :href="root"
        ><img :src="root + 'assets/logo.png'" width="30" height="30" alt="" />Streamarr</a
      >
      <p v-if="page !== 'home'">{{ slogan }}</p>
    </div>
    <div v-for="group in footer" :key="group.title">
      <strong>{{ group.title }}</strong>
      <a v-for="[title, url] in group.links" :key="url" :href="url">{{ title }}</a>
    </div>
    <p class="analytics-note">
      We use self-hosted <a href="https://umami.is/">Umami</a> to measure visits, page views,
      referring sites, approximate locations and device types without cookies. We keep analytics for
      one year and respect Do Not Track and Global Privacy Control.
    </p>
  </footer>
</template>
<script setup>
import { ref, inject, onMounted, onUnmounted } from 'vue'
import { QIcon } from 'quasar'
import {
  mdiGithub,
  mdiInformationOutline,
  mdiLogin,
  mdiStar,
  mdiMenu,
  mdiClose,
  mdiChevronDown,
  mdiMovieOpenOutline,
  mdiPlayCircleOutline,
  mdiGamepadVariantOutline,
  mdiCloudDownloadOutline,
  mdiCogOutline,
  mdiAccountGroupOutline,
} from '@quasar/extras/mdi-v7'
import Home from './ProductHome.vue'
import Link from './ProductLink.vue'
import Apps from './ProductApps.vue'
import { slogan } from './brand.js'
const props = defineProps({ page: String })
const root = inject('siteRoot')
const { url: repo, stars } = __STREAMARR_GITHUB__
const starCount = new Intl.NumberFormat('en-US', {
  notation: stars >= 10000 ? 'compact' : 'standard',
}).format(stars)
const repoLabel =
  stars === null
    ? 'Streamarr on GitHub'
    : `Streamarr on GitHub, ${stars.toLocaleString('en-US')} ${stars === 1 ? 'star' : 'stars'}`
const discord = 'https://discord.gg/q2fNSBRNFC'
const linkAccount = 'https://account.streamarr.luebke.dev/'
const sections = [
  ['gaming', 'Game streaming', mdiGamepadVariantOutline],
  ['smart-play', 'On-demand downloads', mdiCloudDownloadOutline],
  ['library', 'Media library', mdiMovieOpenOutline],
  ['player', 'Video player', mdiPlayCircleOutline],
  ['automation', 'Library automation', mdiCogOutline],
  ['sharing', 'Watch together', mdiAccountGroupOutline],
]
const footer = [
  {
    title: 'Product',
    links: [
      ['Features', root + '#library'],
      ['Apps', root + 'apps/'],
      ['Install server', root + '#install'],
    ],
  },
  {
    title: 'Streamarr Link',
    links: [
      ['Overview', root + 'link/'],
      ['Link login', linkAccount],
      ['Self-hosting', root + 'link/#install'],
    ],
  },
  {
    title: 'Resources',
    links: [
      ['Documentation', root + 'docs/'],
      ['Acknowledgements', root + 'acknowledgements/'],
      ['Media credits', root + 'assets/screenshots/credits/'],
      ['Discord ↗', discord],
      ['GitHub ↗', repo],
      ['Report an issue ↗', repo + '/issues'],
    ],
  },
]
const header = ref(null)
const features = ref(null)
const expanded = ref(false)
const active = ref('')
function dismiss() {
  if (features.value.open) {
    features.value.open = false
    features.value.querySelector('summary').focus()
  }
}
function follow(event) {
  if (event.target.closest('a')) features.value.open = false
}
function leave(event) {
  if (!features.value.contains(event.relatedTarget)) features.value.open = false
}
function outside(event) {
  if (!header.value.contains(event.target)) features.value.open = false
}
let targets = []
function track() {
  active.value = targets.findLast((el) => el.getBoundingClientRect().top <= 112)?.id || ''
}
onMounted(() => {
  document.addEventListener('pointerdown', outside)
  if (props.page === 'home') {
    targets = [...document.querySelectorAll('main section[id],#smart-play')]
    track()
    window.addEventListener('scroll', track, { passive: true })
  }
})
onUnmounted(() => {
  document.removeEventListener('pointerdown', outside)
  window.removeEventListener('scroll', track)
})
</script>
<style scoped>
.sr-only {
  position: absolute;
  clip-path: inset(50%);
  width: 1px;
  height: 1px;
  overflow: hidden;
}
.waves {
  position: absolute;
  inset: 74px 0 auto;
  z-index: -1;
  height: min(50vw, 745px);
  pointer-events: none;
  background:
    radial-gradient(ellipse 52% 62% at 75% 48%, #2545bf57, transparent),
    radial-gradient(ellipse 36% 45% at 56% 65%, #00baff28, transparent);
  mask-image: linear-gradient(to bottom, transparent, #000 20%, #000 82%, transparent);
}
.waves svg {
  width: 100%;
  height: 100%;
}
@media (max-width: 850px) {
  .waves {
    top: 360px;
    height: 68vw;
  }
}
header {
  position: sticky;
  top: 0;
  z-index: 10;
  background: #070a13ed;
  backdrop-filter: blur(20px);
  border-bottom: 1px solid #ffffff12;
}
.content-notice {
  color: #b9c9e2;
  background: #0e192b;
  border-bottom: 1px solid #79baff24;
}
.content-notice > div {
  display: flex;
  align-items: flex-start;
  justify-content: center;
  gap: 0.55rem;
  width: var(--width);
  margin: auto;
  padding: 0.55rem 0;
  font-size: 0.875rem;
  line-height: 1.45;
  text-wrap: pretty;
}
.content-notice .q-icon {
  color: #87caff;
  font-size: 1.1rem;
  margin-top: 0.08em;
}
.content-notice strong {
  color: #eef6ff;
}
.bar,
.brand,
nav,
.tools,
.wide,
.install,
summary,
.destinations a {
  display: flex;
  align-items: center;
}
.bar {
  margin: auto;
  width: var(--width);
  min-height: 76px;
  gap: clamp(1.25rem, 10vw - 5.25rem, 5rem);
}
.brand {
  gap: 0.63rem;
  font-weight: 750;
  font-size: 1.42rem;
  letter-spacing: -0.055em;
  color: white;
}
nav,
.tools {
  gap: clamp(1rem, 5vw - 2.25rem, 2.5rem);
  white-space: nowrap;
  color: #c3cade;
  font-size: 0.94rem;
}
.tools {
  margin-left: auto;
}
.repository,
.stars {
  display: inline-flex;
  align-items: center;
  white-space: nowrap;
}
.repository {
  gap: 0.4rem;
  min-height: 44px;
  min-width: 40px;
  justify-content: center;
  font-weight: 560;
}
.repository .github-icon {
  display: none;
}
.stars {
  gap: 0.2rem;
  color: #f0f6ff;
  font-variant-numeric: tabular-nums;
}
.stars .q-icon {
  font-size: 1.05em;
  color: #ffcd63;
}
.wide,
.install,
summary {
  gap: 0.45rem;
  min-height: 44px;
  font-weight: 560;
}
.install {
  background: #f0f6ff;
  color: #08101f;
  border-radius: 0.72rem;
  padding: 0 1.15rem;
  gap: 0.7rem;
  font-weight: 660;
}
.install:hover {
  background: #a7d5ff;
  color: #080e1f;
}
nav .link-login {
  justify-content: center;
  gap: 0.4rem;
  padding: 0 0.8rem;
  color: #cde7ff;
  border: 1px solid #87caff61;
  border-radius: 0.72rem;
}
.link-login:hover,
.link-login:focus-visible {
  color: white;
  border-color: #87caff;
  background: #82c3ff15;
}
.q-icon {
  font-size: 1.3em;
}
summary {
  list-style: none;
  cursor: pointer;
}
summary::-webkit-details-marker {
  display: none;
}
summary:hover,
details[open] summary,
a[aria-current] {
  color: #87caff;
}
details[open] summary .wide .q-icon {
  transform: rotate(180deg);
}
details {
  position: relative;
}
.destinations {
  position: absolute;
  top: calc(100% + 10px);
  left: -1rem;
  min-width: 17rem;
  background: #111725;
  border: 1px solid #ffffff21;
  border-radius: 1rem;
  padding: 0.55rem;
  box-shadow: 0 16px 40px #0007;
  max-height: calc(100dvh - 92px);
  overflow: auto;
}
.destinations a {
  gap: 0.85rem;
  padding: 0.75rem;
  border-radius: 0.6rem;
  font-weight: 550;
  min-height: 44px;
}
.destinations a:hover,
.destinations a:focus-visible {
  background: #82c3ff15;
  color: white;
}
.destinations .q-icon {
  color: #8bcfff;
}
.compact {
  display: none;
}
footer {
  display: grid;
  grid-template-columns: 2fr repeat(3, 1fr);
  align-items: start;
  gap: 2rem;
  padding: 3rem 0;
  color: #a8b4cb;
  font-size: 0.9rem;
}
.analytics-note {
  grid-column: 1 / -1;
  max-width: 76ch;
  margin: 0;
  line-height: 1.6;
}
.analytics-note a {
  text-decoration: underline;
}
footer strong {
  display: block;
  color: white;
  margin-bottom: 0.6rem;
}
.signature p {
  margin: 0.6rem 0 0;
  font-size: 0.95rem;
  line-height: 1.5;
  text-wrap: balance;
}
footer div a:not(.brand) {
  display: block;
  padding: 0.38rem 0;
  font-weight: 480;
}
@media (max-width: 1050px) {
  .wide {
    display: none;
  }
  .bar {
    min-height: 64px;
    gap: 0.7rem;
  }
  nav {
    order: 3;
  }
  details {
    position: static;
  }
  .compact {
    display: flex;
  }
  summary {
    justify-content: center;
    width: 44px;
  }
  summary .q-icon {
    font-size: 1.62rem;
  }
  .destinations {
    top: calc(100% + 4px);
    left: auto;
    right: 4.5%;
    width: min(91%, 23rem);
    min-width: 0;
    max-height: calc(100dvh - 80px);
  }
  .extra {
    flex-wrap: wrap;
    border-top: 1px solid #ffffff17;
    padding-top: 0.45rem;
    margin-top: 0.35rem;
  }
  .extra a {
    width: 50%;
    font-size: 0.87rem;
  }
  .install {
    min-height: 40px;
    padding: 0 0.9rem;
  }
  .brand {
    font-size: 1.22rem;
    gap: 0.4rem;
  }
  .brand img {
    width: 32px;
    height: 32px;
  }
  footer {
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
  }
  .signature {
    grid-column: 1/-1;
  }
}
@media (max-width: 520px) {
  .github-name {
    display: none;
  }
  .repository .github-icon {
    display: inline-flex;
    font-size: 1.35rem;
  }
  .tools {
    gap: 0.65rem;
  }
  footer {
    grid-template-columns: 1fr 1fr;
  }
  .signature {
    grid-column: auto;
  }
  .bar {
    gap: 0.3rem;
  }
}
@media (max-width: 429px) {
  .server-label {
    display: none;
  }
}
@media (max-width: 390px) {
  .tools,
  .repository {
    gap: 0.3rem;
  }
  .brand {
    font-size: 1.07rem;
    gap: 0.25rem;
  }
  .brand img {
    width: 26px;
    height: 26px;
  }
  .stars {
    font-size: 0.85rem;
  }
  .install {
    font-size: 0.82rem;
    padding: 0 0.6rem;
  }
  .extra a {
    padding: 0.5rem;
  }
}
@media (max-width: 340px) {
  .repository:has(.stars) .github-icon {
    display: none;
  }
}
</style>
