<template>
  <main id="content">
    <section class="app-heading">
      <span class="tag">Streamarr apps</span>
      <h1>Choose your <em>screen.</em></h1>
      <p>
        Your library and playback progress follow you. Use your server’s HTTPS address to sign in on
        Android, Linux and Windows.
      </p>
      <div class="actions">
        <a v-for="client in clients" :key="client.id" class="outline" :href="'#' + client.id"
          ><QIcon :name="client.icon" />{{ client.title }}</a
        >
      </div>
      <p>
        Joining Couch Play? Scan the host’s QR code and open the link in your browser or the Android
        app to
        <a class="link" href="../user-guide/watch-parties/#use-a-phone-as-a-controller"
          >use your phone as a controller</a
        >. No account needed. Video and sound stay on the main screen.
      </p>
    </section>
    <section v-for="client in clients" :key="client.id" :id="client.id" class="client">
      <div>
        <span class="tag">{{ client.status }}</span>
        <h2>{{ client.title }}</h2>
        <p>{{ client.copy }}</p>
        <small v-if="client.id === 'desktop'">
          The app checks for signed updates compatible with your server and asks before installing.
        </small>
        <div class="actions">
          <a class="primary" :href="client.href"
            >{{ client.action }} {{ client.href.startsWith('https://') ? '↗' : '→' }}</a
          >
          <a class="link" :href="client.guide">{{ client.label }} →</a>
        </div>
      </div>
      <a
        :href="'../assets/screenshots/' + client.shot + '.jpg'"
        @click.exact.prevent="preview(client)"
      >
        <img
          :src="'../assets/screenshots/previews/' + client.shot + '-800.webp'"
          :alt="client.alt"
          :loading="client.id === 'browser' ? 'eager' : 'lazy'"
        />
      </a>
    </section>
  </main>
  <Viewer ref="viewer" :shot="shot" />
</template>
<script setup>
import { ref } from 'vue'
import { QIcon } from 'quasar'
import { mdiWeb, mdiAndroid, mdiMonitor } from '@quasar/extras/mdi-v7'
import Viewer from './ProductViewer.vue'
const viewer = ref(null)
const shot = ref([])
function preview(client) {
  shot.value = [client.shot, client.title, null, client.alt]
  viewer.value.show()
}
const { version, release } = __STREAMARR_GITHUB__
const clients = [
  {
    id: 'browser',
    icon: mdiWeb,
    title: 'Browser',
    status: 'Included with your server',
    copy: 'Open your server URL to watch, read, listen or play. Sign in with your Streamarr account directly in your browser.',
    href: '../user-guide/account/',
    action: 'Sign-in guide',
    guide: '../#install',
    label: 'Install server',
    shot: 'movie',
    alt: 'Interstellar with the Watch button, movie actions and cast beside the synopsis',
  },
  {
    id: 'android',
    icon: mdiAndroid,
    title: 'Android',
    status: `${version} · Direct or Firebase`,
    copy: 'Play with touch controls or a gamepad while a show runs in the corner. With download permission, save movies, episodes, music and supported books offline. You can also download upcoming episodes automatically on unmetered Wi-Fi.',
    href: release,
    action: 'Get the signed APK',
    guide: '../user-guide/android/',
    label: 'Android guide',
    shot: 'rdr-android-pip',
    alt: 'Android game stream with picture-in-picture video',
  },
  {
    id: 'desktop',
    icon: mdiMonitor,
    title: 'Desktop',
    status: `Linux & Windows · ${version}`,
    copy: 'Play with a controller, mouse or keyboard. With download permission, take movies, episodes, music and supported books offline. On Linux with Wayland, spread Couch Play across monitors. On Windows, set up GStreamer and mpv first.',
    href: release,
    action: 'Get desktop installers',
    guide: '../user-guide/desktop/#installation',
    label: 'Setup guide',
    shot: 'games',
    alt: 'The desktop games library with Red Dead Redemption 2 and recent games',
  },
]
</script>
<style scoped>
.app-heading {
  text-align: center;
}
.app-heading p {
  margin-inline: auto;
  max-width: 55ch;
}
.app-heading .actions {
  justify-content: center;
}
.client {
  display: grid;
  grid-template-columns: 39% 55%;
  gap: 6%;
  align-items: center;
  border-top: 1px solid #ffffff1a;
}
.client:nth-child(odd) {
  grid-template-columns: 55% 39%;
}
.client:nth-child(odd) > a {
  grid-column: 1;
  grid-row: 1;
}
.client > a {
  cursor: zoom-in;
}
@media (max-width: 850px) {
  .client,
  .client:nth-child(odd) {
    grid-template-columns: 100%;
    gap: 2rem;
  }
  .client:nth-child(odd) > a {
    grid-row: auto;
  }
  .app-heading .outline {
    padding: 0.75rem 0.6rem;
  }
}
</style>
