<template>
  <div class="gallery" @keydown.left.prevent="advance(-1)" @keydown.right.prevent="advance(1)">
    <a
      class="gallery-screen"
      :href="'assets/screenshots/' + shot[0] + '.jpg'"
      @click.exact.prevent="viewer.show()"
      v-touch-swipe.horizontal="swipe"
    >
      <img
        :src="preview + '-800.webp'"
        :srcset="large ? preview + '-800.webp 800w, ' + preview + '-1600.webp 1600w' : undefined"
        :sizes="large ? '(max-width: 1050px) 90vw, min(62vw, 895px)' : undefined"
        loading="lazy"
        :alt="shot[3]"
      />
    </a>
    <div
      class="gallery-options"
      :style="{ '--gallery-count': shots.length }"
      role="group"
      :aria-label="name + ' screenshots'"
    >
      <a
        v-for="([file, title, caption], i) in shots"
        :key="file"
        :href="'assets/screenshots/' + file + '.jpg'"
        :data-slide="file"
        :aria-current="i === index ? 'true' : undefined"
        @click.exact.prevent="index = i"
      >
        <img :src="'assets/screenshots/previews/' + file + '-320.webp'" alt="" loading="lazy" />
        <span
          >{{ title }}<small>{{ caption }}</small></span
        >
      </a>
    </div>
  </div>
  <div class="gallery-info">
    <small aria-live="polite">{{ shot[2] }}</small>
    <span v-if="player">
      Web player · <a class="link" href="assets/screenshots/credits/#web-player">Sintel credits</a>
    </span>
    <span v-else-if="music">
      Web app · <a class="link" href="assets/screenshots/credits/#music">Music credits</a>
    </span>
    <span v-else-if="books">
      Web app ·
      <a class="link" href="assets/screenshots/credits/#books-and-epub-reader">Book credits</a>
    </span>
    <span v-else>{{
      shot[0].startsWith('rdr-')
        ? 'Google Pixel · Experimental Android client'
        : 'Linux desktop app'
    }}</span>
    <a
      v-for="[file, title, alt] in shot.slice(4)"
      :key="file"
      class="link"
      :href="'assets/screenshots/' + file + '.jpg'"
      @click.exact.prevent="emit('preview', file, title, alt)"
      >{{ title }} ↗</a>
    <a v-if="music" class="link" href="user-guide/music/">Read the music guide →</a>
    <a
      v-else-if="books"
      class="link"
      :href="shot[0] === 'epub' ? 'user-guide/books/#the-epub-reader' : 'user-guide/books/'"
    >
      Read the books guide →
    </a>
    <a v-else class="link" :href="guide">{{ label }} →</a>
  </div>
  <Viewer ref="viewer" :shot="shot" :index="index" :count="shots.length" @advance="advance" />
</template>
<script setup>
import { computed, ref } from 'vue'
import Viewer from './ProductViewer.vue'
const emit = defineEmits(['preview'])
const props = defineProps({
  shots: Array,
  name: String,
  label: String,
  guide: String,
})
const viewer = ref(null)
const index = ref(0)
const shot = computed(() => props.shots[index.value])
const preview = computed(() => 'assets/screenshots/previews/' + shot.value[0])
const player = computed(() => shot.value[0].startsWith('player'))
const music = computed(() => ['music', 'music-player'].includes(shot.value[0]))
const books = computed(() => ['books', 'epub'].includes(shot.value[0]))
const large = computed(() => player.value || music.value || books.value || shot.value[0].startsWith('rdr-'))
function advance(delta) {
  index.value = (index.value + delta + props.shots.length) % props.shots.length
}
function swipe({ direction }) {
  advance(direction === 'left' ? 1 : -1)
}
defineExpose({
  select(file) {
    index.value = Math.max(
      0,
      props.shots.findIndex((s) => s[0] === file),
    )
  },
})
</script>
