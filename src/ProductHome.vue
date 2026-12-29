<template>
  <main id="content">
    <section class="intro">
      <div>
        <span class="tag">Open source · Always free to self-host</span>
        <h1>
          {{ lead }} <em>{{ emphasis }}</em>
        </h1>
        <p>Stream your library and play PC or console games on the devices you already own.</p>
        <div class="actions">
          <a class="primary" href="#install"><QIcon :name="mdiDocker" />Install server</a>
          <a class="outline" href="apps/">Get apps →</a>
        </div>
      </div>
      <DeviceScene />
      <div class="library-links" role="group" aria-label="Explore the library">
        <a
          v-for="[title, href, icon] in categories"
          :key="title"
          :href="href"
          @click.exact="select(href)"
        >
          <svg
            viewBox="0 0 24 24"
            width="22"
            height="22"
            fill="none"
            stroke="currentColor"
            stroke-width="1.7"
            stroke-linejoin="round"
            stroke-linecap="round"
            aria-hidden="true"
          >
            <path :d="icon" /></svg
          >{{ title }}</a
        >
      </div>
    </section>

    <section id="library" :class="{ 'is-playing': inPlayer }" aria-labelledby="library-title">
      <span
        v-for="name in mediaAnchors"
        :id="name"
        :key="name"
        class="anchor"
        aria-hidden="true"
      ></span>
      <span class="tag">Media library</span>
      <h2 id="library-title">Pick up <em>where you left off.</em></h2>
      <div class="library-intro">
        <p>
          Find a movie, episode, album or book in one search. Save favorites, make lists and take
          supported titles offline on Android and desktop.
        </p>
        <p>
          Watch <a class="link" href="user-guide/streaming/#hdr-playback">HDR video</a> on
          compatible screens or tone-map it to SDR when transcoding to H.264. Cast with Chromecast,
          AirPlay or DLNA.
        </p>
      </div>
      <div class="gallery-switch" role="group" aria-label="Explore screenshots">
        <a href="#library" :aria-current="!inPlayer || undefined" @click.exact="select('#library')"
          >Library</a
        >
        <a href="#player" :aria-current="inPlayer || undefined" @click.exact="select('#player')"
          >Player &amp; reader</a
        >
      </div>
      <Gallery
        ref="library"
        :key="inPlayer"
        :name="inPlayer ? 'Playback and reading' : 'Library'"
        :shots="inPlayer ? playerShots : libraryShots"
        :guide="inPlayer ? 'user-guide/streaming/#player-controls' : 'user-guide/dashboard/'"
        :label="inPlayer ? 'Explore the player controls' : 'Explore the home screen'"
        @preview="show"
      />
    </section>

    <section class="automation" id="automation" aria-labelledby="automation-title">
      <span class="anchor" id="smart-play" aria-hidden="true"></span>
      <div>
        <span class="tag">On-demand downloads</span>
        <h2 id="automation-title">Missing a title? <em>Press play.</em></h2>
        <p>
          Search everything your indexers offer and keep only your favorites on disk. When you press
          play, Streamarr downloads the movie, episode or song you’ve picked.
        </p>
        <p>
          If your connection is fast enough to stay ahead of playback, you can start watching
          supported videos while they download. That way, you don’t have to store every movie or
          episode in advance.
        </p>
        <a class="link" href="docs/#automate-your-library">Set up library automation →</a>
      </div>
      <ol class="workflow">
        <li>
          <a href="administration/indexers/">Find a release →</a>
          Check Newznab and Torznab for your preferred language and quality. Follow new releases via
          RSS.
        </li>
        <li>
          <a href="administration/downloaders/#the-built-in-downloader-services"
            >Manage one queue →</a
          >
          Use the built-in Usenet and BitTorrent downloaders. Prefetch the next episode while you
          watch.
        </li>
        <li>
          <a href="administration/smart-collections/">Build smart collections →</a>
          Import artwork and metadata, then organize titles with Trakt, IMDb or Letterboxd lists.
        </li>
      </ol>
    </section>

    <section id="gaming" aria-labelledby="gaming-title">
      <div class="gaming-setup">
        <span class="tag">Game streaming</span>
        <h2 id="gaming-title">One GPU. <em>Multiple players.</em></h2>
      </div>
      <div class="gaming-setup">
        <p>
          Run different games at the same time. Play at up to <strong>120 FPS</strong> on supported
          hardware with touch controls, a gamepad or a mouse and keyboard.
        </p>
        <a class="link" href="user-guide/games/#playing-a-game"
          >Find PC and console game releases on your indexers →</a
        >
      </div>
      <Gallery
        ref="gaming"
        name="Gaming"
        :shots="gamingShots"
        guide="user-guide/games/"
        label="Game streaming guide"
      />
      <GamePlatforms />
    </section>

    <section id="couch-play" aria-labelledby="couch-title">
      <span id="sharing" class="anchor" aria-hidden="true"></span>
      <div>
        <span class="tag">Couch Play &amp; parties</span>
        <h2 id="couch-title">One couch. <em>Up to four players.</em></h2>
        <p>
          Share one game with four controllers or split the screen into two to four independent
          streams. On Linux with Wayland, arrange them
          <a class="link" href="user-guide/watch-parties/#multiple-monitors-on-linux"
            >across monitors</a
          >.
        </p>
        <p class="phone-tip">
          <a class="link" href="user-guide/watch-parties/#use-a-phone-as-a-controller"
            >Short a controller?</a
          >
          Guests scan one QR code and use a phone as a gamepad in the browser or Android app. The
          host approves each guest. No account needed.
        </p>
        <p>
          Playing apart? <a class="link" href="user-guide/watch-parties/">Start a party</a>
          to watch in sync or pass a controller between friends.
          <a
            class="link"
            href="assets/screenshots/party.jpg"
            @click.exact.prevent="show('party', 'Parties', 'Streamarr party and playback controls')"
            >See a party →</a
          >
        </p>
      </div>
      <div class="couch-shots">
        <a
          v-for="[file, label, alt, height] in couchShots"
          :key="file"
          :class="file"
          :href="'assets/screenshots/' + file + '.jpg'"
          @click.exact.prevent="show(file, label, alt)"
        >
          <img
            :src="'assets/screenshots/previews/' + file + '-800.webp'"
            width="800"
            :height="height"
            loading="lazy"
            :alt="alt"
          />
        </a>
      </div>
    </section>

    <section id="connections" aria-labelledby="connections-title">
      <span id="home-assistant" class="anchor" aria-hidden="true"></span>
      <span class="tag">Connections &amp; access</span>
      <h2 id="connections-title">Your household. <em>Your rules.</em></h2>
      <div class="integrations">
        <a href="administration/user-management/"
          ><strong>Accounts →</strong> Invite users, set permissions and parental controls, or
          connect an OIDC provider.</a
        >
        <a href="user-guide/home-assistant/"
          ><strong>Home Assistant →</strong> Install via HACS to dim the lights on playback, switch
          rooms or start a game.</a
        >
        <a href="administration/mcp/"
          ><strong>MCP →</strong> Let an assistant find titles. Grant playback control, game
          snapshots and input separately.</a
        >
        <a href="link/"
          ><strong>Streamarr Link →</strong> Connect away from home, pair by QR code and get push
          notifications.</a
        >
      </div>
    </section>

    <section id="install">
      <span class="tag">Guided setup · Docker Compose</span>
      <h2>Start with a Linux server.</h2>
      <p>
        Install <a class="link" :href="release">Streamarr {{ version }}</a> on x86-64 Linux. Run
        this in a fresh directory, then choose storage, GPUs and HTTPS settings.
      </p>
      <div class="shell">
        <pre><code>{{ commands }}</code></pre>
        <q-btn flat no-caps class="outline" aria-live="polite" :label="copyLabel" @click="copy" />
      </div>
      <p>
        Open the address in your terminal and enter the private setup key within 30 minutes. Run the
        same script again to manage your server.
      </p>
      <div class="actions">
        <a class="primary" href="getting-started/installation/">Installation guide</a>
        <a class="outline" href="getting-started/quick-start/">First library →</a>
        <a class="link" href="administration/updates/">Updating an existing server?</a>
      </div>
    </section>
  </main>
  <Viewer ref="viewer" :shot="single" />
</template>
<script setup>
import { ref, nextTick, onMounted, onUnmounted } from 'vue'
import { mdiDocker } from '@quasar/extras/mdi-v7'
import { QIcon, copyToClipboard } from 'quasar'
import DeviceScene from './DeviceScene.vue'
import GamePlatforms from './GamePlatforms.vue'
import Gallery from './ProductGallery.vue'
import Viewer from './ProductViewer.vue'
import { headline } from './brand.js'

const [lead, emphasis] = headline
const commands = __STREAMARR_INSTALL__
const { version, release } = __STREAMARR_GITHUB__
const copyLabel = ref('Copy')
const library = ref(null)
const gaming = ref(null)
const inPlayer = ref(false)
const viewer = ref(null)
const single = ref([])
function show(file, title, alt) {
  single.value = [file, title, null, alt]
  viewer.value.show()
}
async function select(href) {
  const name = href.slice(1)
  if (name === 'gaming') return gaming.value.select('games')
  if (name === 'launchers' || name === 'platforms') {
    const platforms = document.getElementById('platforms')
    platforms.open = true
    document.getElementById(name).scrollIntoView()
    return
  }
  if (name !== 'library' && !mediaAnchors.includes(name)) return
  const shot = aliases[name] || name
  inPlayer.value = playerShots.some(([key]) => key === shot)
  await nextTick()
  library.value.select(shot)
}
function syncCategory() {
  select(location.hash)
}
onMounted(() => {
  syncCategory()
  window.addEventListener('hashchange', syncCategory)
})
onUnmounted(() => window.removeEventListener('hashchange', syncCategory))
async function copy() {
  try {
    await copyToClipboard(commands)
    copyLabel.value = 'Copied'
  } catch {
    copyLabel.value = 'Select text manually'
  }
  setTimeout(() => {
    copyLabel.value = 'Copy'
  }, 2500)
}
const categories = [
  ['Movies', '#movie', 'M3 4h18v16H3z M7 4v16 M17 4v16 M3 9h4 M3 15h4 M17 9h4 M17 15h4 M7 12h10'],
  ['TV series', '#series', 'M2 5h20v13H2z M8 21h8 M10 9l5 2.5-5 2.5z'],
  [
    'Music',
    '#music',
    'M9 17V6l12-3v11 M9 10l12-3 M9 17a3.5 3 0 1 1-7 0 3.5 3 0 1 1 7 0 M21 14a3.5 3 0 1 1-7 0 3.5 3 0 1 1 7 0',
  ],
  [
    'Games',
    '#gaming',
    'M8 6h8c3 0 4 2 5 7l1 5c0 3-3 3-5 0l-2-2H9l-2 2c-2 3-5 3-5 0l1-5c1-5 2-7 5-7z M6 11h4 M8 9v4 M15 12h.2 M18 10h.2',
  ],
  ['Books', '#books', 'M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14'],
  [
    'Audiobooks',
    '#audiobooks',
    'M3 15v-3a9 9 0 0 1 18 0v3 M3 14h4v7H5a2 2 0 0 1-2-2z M21 14h-4v7h2a2 2 0 0 0 2-2z',
  ],
]
const libraryShots = [
  [
    'movie',
    'Movies',
    'Choose audio and subtitles, then resume on another screen.',
    'Interstellar with a single row of movie actions and the cast beside the synopsis',
  ],
  [
    'series',
    'TV series',
    'Browse seasons, resume episodes and skip marked intros.',
    'The Last of Us with the next episode, show controls, season tabs and cast',
  ],
  [
    'music',
    'Music',
    'Browse albums and singles while the mini player keeps your track in reach.',
    'Wu-Tang Clan albums and singles with C.R.E.A.M. playing in the mini player',
    ['audio', 'Album view', 'Enter the Wu-Tang (36 Chambers) with the current song highlighted'],
    ['music-mobile', 'Phone library', 'Album shortcuts and a mini player above the navigation bar'],
  ],
  [
    'books',
    'Books',
    'Browse ebooks and audiobooks together. Group your favorites into reading lists.',
    'Books library with two rows of covers for adventures, mysteries and classic novels',
  ],
]
const playerShots = [
  [
    'player',
    'Video',
    'White ticks mark chapter breaks. Gold marks the intro and purple marks the outro.',
    'Sintel playing with chapter ticks, a gold intro and a purple outro on the timeline',
  ],
  [
    'player-intro',
    'Skip intro',
    'Jump past the opening or hover over the timeline to preview a later scene.',
    'Skip Intro beside the opening titles and a thumbnail preview of chapter three',
  ],
  [
    'player-outro',
    'Skip credits',
    'Skip the closing credits or stay for the last scene.',
    'The Skip Credits button during the marked outro of Sintel',
  ],
  [
    'music-player',
    'Music',
    'Jump to a lyric, queue the next track or switch playback to another device.',
    'C.R.E.A.M. by Wu-Tang Clan in the expanded web player with artwork and playback controls',
    ['music-player-mobile', 'Phone player', 'Album artwork and playback controls for C.R.E.A.M.'],
    ['music-queue-mobile', 'Play queue', 'Wu-Tang Clan album queue with C.R.E.A.M. highlighted'],
  ],
  [
    'epub',
    'Reader',
    'Set your preferred text size and continue reading on another device.',
    'Alice’s Adventures in Wonderland in the EPUB reader with an illustration of the White Rabbit',
  ],
]
const aliases = { library: 'movie', audio: 'music', audiobooks: 'books', reader: 'epub' }
const mediaAnchors = [
  ...libraryShots.map(([key]) => key),
  ...playerShots.map(([key]) => key),
  'audio',
  'audiobooks',
  'reader',
]
const couchShots = [
  [
    'couch-local',
    'Couch Play · Local multiplayer',
    'Couch Play with Local multiplayer selected for four players',
    790,
  ],
  [
    'couch-split',
    'Couch Play · Split screen',
    'Four streams in a grid with player four choosing a different game',
    1597,
  ],
  [
    'couch-phone',
    'Couch Play · Phone controller',
    'Player 2 using a phone as a gamepad with touch buttons and two sticks',
    370,
  ],
]
const gamingShots = [
  [
    'games',
    'Game library',
    'Start a game from its poster or jump back into a running session.',
    'Red Dead Redemption 2 above the Continue Playing row in the games library',
  ],
  [
    'rdr-android-touch',
    'Touch controls',
    'Move and resize the controls or connect a gamepad.',
    'An Android game stream with a virtual stick, directional pad and a 120 FPS readout',
  ],
  [
    'rdr-android-pip',
    'Picture-in-picture',
    'Watch a show or play music alongside your game. Adjust both volumes separately.',
    'An episode playing over an Android game stream with media controls docked below the toolbar',
  ],
  [
    'paired-session',
    'Linked streams',
    'See which episode belongs to your game and rejoin from another device.',
    'A colored frame joins a game and an episode in Continue Watching on the Linux desktop',
  ],
]
</script>
