<template>
  <main id="content">
    <section class="app-heading">
      <span class="tag">Streamarr apps</span>
      <h1>Choose your <em>screen.</em></h1>
      <p>
        Sign in with your server address on any device. Your library and playback progress follow
        you.
      </p>
      <div class="actions">
        <a v-for="client in clients" :key="client.id" class="outline" :href="'#' + client.id"
          ><QIcon :name="client.icon" />{{ client.title }}</a
        >
      </div>
    </section>
    <section v-for="client in clients" :key="client.id" :id="client.id" class="client">
      <div>
        <span class="tag">{{ client.status }}</span>
        <h2>{{ client.title }}</h2>
        <p>{{ client.copy }}</p>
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
    alt: 'Movie details in the Streamarr web app',
  },
  {
    id: 'android',
    icon: mdiAndroid,
    title: 'Android',
    status: 'Experimental · Build from source',
    copy: 'Play with touch controls or a gamepad while a show runs in the corner. Save movies and episodes offline if your account allows downloads.',
    href: 'https://github.com/luebke-dev/streamarr/tree/main/frontend/native/android#debug-build',
    action: 'Build the Android app',
    guide: '../user-guide/games/',
    label: 'Gaming guide',
    shot: 'rdr-android-pip',
    alt: 'Android game stream with picture-in-picture video',
  },
  {
    id: 'desktop',
    icon: mdiMonitor,
    title: 'Desktop',
    status: 'Linux & Windows · Preview 4',
    copy: 'Use a controller in couch mode or play high-bitrate video with mpv. On Windows, install GStreamer and mpv before opening the app.',
    href: 'https://github.com/luebke-dev/streamarr/releases/tag/desktop-preview-2026.2.1-4',
    action: 'Download preview',
    guide: '../user-guide/desktop/#installation',
    label: 'Setup guide',
    shot: 'games',
    alt: 'The shared game library interface with games ready to play',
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
