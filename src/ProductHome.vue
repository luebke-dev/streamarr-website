<template>
  <main id="content">
    <section class="intro">
      <div>
        <span class="tag">Open source · Always free to self-host</span>
        <h1>
          {{ lead }} <em>{{ emphasis }}</em>
        </h1>
        <p>
          Stream movies, series, music, books and audiobooks. Play different games at the same time
          on one GPU.
        </p>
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

    <section id="gaming" aria-labelledby="gaming-title">
      <div class="gaming-setup">
        <span class="tag">Game Streaming</span>
        <h2 id="gaming-title">One GPU. <em>Multiple players.</em></h2>
        <p>
          Play on your PC while a friend plays a different game on Android. The same server can
          stream a film to the TV and music to a tablet.
        </p>
        <p>
          Play PC games through Linux or Wine and bring your own console games. Use a
          controller, mouse and keyboard or touch controls.
        </p>
        <p>
          Streamarr searches your Newznab and Torznab indexers for
          <a class="link" href="user-guide/games/#playing-a-game">PC and console game releases</a>.
          Choose a version for your platform. Some games need a launcher or emulator after download.
        </p>
        <small>
          Stream at up to <strong>120 FPS</strong> on supported hardware. Set session limits to suit
          your GPU, RAM and resolution.
        </small>
        <div class="actions">
          <a class="link" href="#couch-play">Explore Couch Play ↓</a>
          <a class="link" href="apps/">Choose a gaming device →</a>
          <a class="link" href="#launchers">See launchers ↓</a>
          <a class="link" href="#platforms">See supported platforms ↓</a>
        </div>
      </div>
      <GameLaunchers />
      <GamePlatforms />
      <Gallery
        ref="gaming"
        name="Gaming"
        :shots="gamingShots"
        guide="user-guide/games/"
        label="Game streaming guide"
      />
    </section>
    <section id="couch-play" aria-labelledby="couch-title">
      <div>
        <span class="tag">Couch Play</span>
        <h2 id="couch-title">One couch. <em>Up to four players.</em></h2>
        <p>Open <strong>Parties → Couch Play</strong> and choose how to play.</p>
        <dl>
          <dt>Local multiplayer</dt>
          <dd>
            Pick a game with local co-op or versus play. Up to four controllers share a single
            stream.
          </dd>
          <dt>Split screen</dt>
          <dd>
            Run two to four independent streams of the same or different games on one screen. On
            Linux with Wayland, the desktop app can put
            <a class="link" href="user-guide/watch-parties/#multiple-monitors-on-linux"
              >two players on each of two monitors</a
            >.
          </dd>
        </dl>
        <p class="phone-tip">
          <a class="link" href="user-guide/watch-parties/#use-a-phone-as-a-controller"
            >Short a controller? Use your phone.</a
          >
          Scan the shared QR code and open the link in your browser or the Streamarr Android app.
          The host approves each guest. No account needed. Your phone sends gamepad input only.
          Video and sound stay on the main screen.
        </p>
        <a class="link" href="user-guide/watch-parties/#couch-play-on-one-device"
          >Set up Couch Play →</a
        >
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
    <section class="together" id="smart-play">
      <a
        href="assets/screenshots/charge-detail.jpg"
        @click.exact.prevent="show('charge-detail', 'Movie details')"
      >
        <img
          :src="'assets/screenshots/charge-detail.jpg'"
          loading="lazy"
          alt="The Wild Robot with compact playback controls and the voice cast below the synopsis"
          width="932"
          height="1441"
        />
      </a>
      <div>
        <span class="tag">Smart Play · On-demand downloads</span>
        <h2>Missing a title? <em>Press play.</em></h2>
        <p>
          Press Play on a movie, TV episode or song. Streamarr searches your indexers and starts
          playback as soon as your downloader has enough data.
        </p>
        <p>
          With a fast connection you can keep a smaller library on disk and save your
          <a class="link" href="user-guide/favorites/">favorites</a> for the long term.
        </p>
        <a class="link" href="user-guide/streaming/#smart-play">How Smart Play works →</a>
        <small
          >Enable downloads per <a class="link" href="administration/libraries/">library</a> and set
          <a class="link" href="administration/user-management/">limits for each user</a>.</small
        >
      </div>
    </section>
    <section id="library">
      <span
        v-for="name in ['movie', 'series', 'audio', 'music', 'books', 'audiobooks']"
        :id="name"
        :key="name"
        class="anchor"
        aria-hidden="true"
      ></span>
      <span class="tag">Media library</span>
      <h2>Your whole library <em>in one search.</em></h2>
      <p>
        Search movies, series, music, games, books and audiobooks together. Save favorites, build
        lists across libraries and pick up where you left off on another device.
      </p>
      <Gallery
        ref="library"
        name="Library"
        :shots="libraryShots"
        @preview="show"
        guide="user-guide/dashboard/"
        label="Explore the home screen"
      />
    </section>
    <section id="player" aria-labelledby="player-title">
      <span id="music-player" class="anchor" aria-hidden="true"></span>
      <span id="reader" class="anchor" aria-hidden="true"></span>
      <span id="epub" class="anchor" aria-hidden="true"></span>
      <span class="tag">Video, music &amp; EPUB reader</span>
      <h2 id="player-title">Find your <em>place.</em></h2>
      <p>
        Hover over the timeline to see a scene, skip an intro or jump to the next chapter. Queue an
        album and follow synchronized lyrics, or pick up a book on another screen at the page you
        last read.
      </p>
      <p>
        Watch <a class="link" href="user-guide/streaming/#hdr-playback">HDR video</a> directly on
        compatible displays and players. When transcoding to H.264, Streamarr can tone-map HDR to
        SDR.
      </p>
      <Gallery
        ref="playback"
        name="Playback and reading"
        :shots="playerShots"
        @preview="show"
        guide="user-guide/streaming/#player-controls"
        label="Explore the player controls"
      />
    </section>
    <section class="automation" id="automation">
      <div>
        <span class="tag">Library automation</span>
        <h2>Replace your <em>*arr stack.</em></h2>
        <p>
          Follow a series once. Streamarr checks RSS feeds and indexers, selects a release in your
          preferred language and quality, then downloads and imports new episodes.
        </p>
        <p>
          Your household can request titles in the app. With
          <a class="link" href="#smart-play">Smart Play</a>, you can start watching while a
          compatible download is still running.
        </p>
        <a class="link" href="docs/#automate-your-library">Set up automatic downloads →</a>
      </div>
      <ol class="workflow">
        <li>
          <a href="administration/indexers/">Find a release →</a>Search Newznab and Torznab sources.
          Check for quality upgrades automatically.
        </li>
        <li>
          <a href="administration/downloaders/#the-built-in-downloader-services"
            >Use built-in downloaders →</a
          >Manage <b>Usenet</b> and <b>BitTorrent</b> in one queue. Choose your services in the
          admin panel.
        </li>
        <li>
          <a href="administration/smart-collections/">Organize your library →</a>Import files with
          artwork and metadata. Build smart collections from Trakt, IMDb or Letterboxd lists.
        </li>
      </ol>
    </section>
    <section id="sharing">
      <div class="together">
        <a href="assets/screenshots/party.jpg" @click.exact.prevent="show('party', 'Parties')"
          ><img
            :src="'assets/screenshots/previews/party-800.webp'"
            width="800"
            height="867"
            alt="Creating a party with a shared controller and choosing who can control playback"
            loading="lazy"
        /></a>
        <div>
          <span class="tag">Parties · Web, desktop &amp; Android</span>
          <h2>Watch together. <em>Pass the controller.</em></h2>
          <p>
            Share an eight-character party code to watch in sync across devices. When one person
            pauses, everyone pauses. Each account keeps its own history and favorites.
          </p>
          <p>
            Join a game as a spectator, take turns with one controller or claim a free one to play
            together in a local multiplayer game.
          </p>
          <a class="link" href="user-guide/watch-parties/">Start a party →</a>
        </div>
      </div>
      <div class="integrations">
        <a href="user-guide/desktop/"
          ><strong>Desktop &amp; TV →</strong>Use a controller or remote in couch mode. Play files
          directly or let the server transcode with GPU acceleration.</a
        >
        <a href="user-guide/devices/"
          ><strong>Cast &amp; go offline →</strong>Cast to Chromecast, AirPlay or DLNA. With
          download permission, save movies, episodes, music and supported books on Android or
          desktop.</a
        >
        <a href="administration/user-management/"
          ><strong>Run your server →</strong>Invite people, set parental controls and manage group
          permissions. Use local accounts or OIDC sign-in.</a
        >
        <a href="administration/mcp/"
          ><strong>Connect an assistant →</strong>Sign in through your browser or use a
          personal MCP key. Choose whether your assistant can control players, start games, see
          game snapshots or send gamepad, keyboard and mouse input.</a
        >
      </div>
    </section>
    <section id="home-assistant" class="automation" aria-labelledby="home-assistant-title">
      <div>
        <span class="tag">Home Assistant</span>
        <h2 id="home-assistant-title">Press play. <em>Dim the lights.</em></h2>
        <p>
          Connect your account in the browser. Each device becomes a Home Assistant media player.
          Dim the lights when a film starts and bring them back up when you pause.
        </p>
        <div class="actions">
          <a
            class="primary"
            href="https://my.home-assistant.io/redirect/hacs_repository/?owner=luebke-dev&amp;repository=streamarr-home-assistant&amp;category=integration"
            ><QIcon :name="mdiHomeAssistant" aria-hidden="true" />Install via HACS</a
          >
          <a class="link" href="user-guide/home-assistant/">Setup guide →</a>
        </div>
      </div>
      <ol class="workflow">
        <li>
          <a href="user-guide/home-assistant/#browse-and-play">Pick a title →</a>
          Browse covers, start an album and change the play queue, shuffle or repeat from your dashboard.
        </li>
        <li>
          <a href="user-guide/home-assistant/#transfer-playback">Switch rooms →</a>
          Continue a film, episode, song or audiobook on another device. The first player pauses
          once the second starts playing.
        </li>
        <li>
          <a href="user-guide/home-assistant/#start-or-end-a-game">Control your games →</a>
          Start an installed game on your PC, tell active sessions from parked ones or end a session
          after saving. You choose which actions to allow.
        </li>
      </ol>
    </section>
    <section class="link-invite">
      <div>
        <span class="tag">Streamarr Link · Optional</span>
        <h2>Take your server <em>with you.</em></h2>
        <p>
          Link relays media and games, lets you sign in to Streamarr apps by QR code and backs up
          your settings. Your files stay on your server. Self-hosting remains free.
        </p>
      </div>
      <a class="outline" href="link/">Explore Streamarr Link →</a>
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
import { ref, onMounted, onUnmounted } from 'vue'
import { mdiDocker, mdiHomeAssistant } from '@quasar/extras/mdi-v7'
import { QIcon, copyToClipboard } from 'quasar'
import DeviceScene from './DeviceScene.vue'
import GameLaunchers from './GameLaunchers.vue'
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
const playback = ref(null)
const viewer = ref(null)
const single = ref([])
function show(file, title, alt) {
  single.value = [file, title, null, alt]
  viewer.value.show()
}
function select(href) {
  if (href === '#gaming') gaming.value.select('games')
  else if (href === '#reader' || href === '#epub') playback.value.select('epub')
  else if (href === '#player' || href === '#music-player') playback.value.select(href.slice(1))
  else if (href === '#audio') library.value.select('music')
  else if (href === '#audiobooks') library.value.select('books')
  else if (libraryShots.some(([key]) => '#' + key === href)) library.value.select(href.slice(1))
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
