<template>
  <div
    class="streams"
    role="img"
    aria-label="Streamarr playing a film on TV, games on a desktop PC, a series on a laptop, music on a tablet and the mobile library on a phone. A keyboard, mouse and gamepad sit in front."
  >
    <div class="tower"><span></span></div>
    <div v-for="[device, shot] in devices" :key="device" class="device" :class="device">
      <img
        :src="'assets/screenshots/previews/' + shot + '.webp'"
        :fetchpriority="device === 'television' ? 'high' : 'auto'"
        alt=""
      />
      <div v-if="device === 'television'" class="tv-player" aria-hidden="true">
        <div class="film-title"><QIcon :name="mdiArrowLeft" /> Sintel</div>
        <div class="timeline"></div>
        <div class="playback">
          <QIcon :name="mdiPause" />
          <QIcon :name="mdiRewind10" />
          <QIcon :name="mdiFastForward10" />
          <span>08:12 / 14:48</span>
          <QIcon :name="mdiSubtitles" />
          <QIcon :name="mdiCog" />
          <QIcon :name="mdiFullscreen" />
        </div>
      </div>
    </div>
    <svg class="gear" viewBox="0 0 1000 640" aria-hidden="true">
      <defs>
        <linearGradient id="alloy" x2="0" y2="1">
          <stop stop-color="#a8bed7" />
          <stop offset=".15" stop-color="#50617b" />
          <stop offset=".6" stop-color="#263147" />
          <stop offset="1" stop-color="#101724" />
        </linearGradient>
        <linearGradient id="keycap" x2="0" y2="1">
          <stop stop-color="#657185" />
          <stop offset=".25" stop-color="#374154" />
          <stop offset="1" stop-color="#1b2230" />
        </linearGradient>
        <radialGradient id="stick">
          <stop stop-color="#171c29" />
          <stop offset=".7" stop-color="#2d3747" />
          <stop offset=".8" stop-color="#687589" />
          <stop offset="1" stop-color="#080c13" />
        </radialGradient>
      </defs>
      <g transform="translate(24 535) rotate(-4 140 30)">
        <path
          d="M22 0H256L278 59V65Q278 68 274 68H4Q0 68 0 64V59Z"
          fill="url(#alloy)"
          stroke="#8694a7"
          stroke-width="1.5"
        />
        <path d="M3 59L23 1H255L275 59Z" fill="#090d15" stroke="#a2afbf" stroke-width="2" />
        <g
          v-for="(row, i) in keyboard"
          :key="i"
          :transform="`translate(${24 - i * 4} ${4 + i * 11}) scale(${1 + (i * 8) / 230} 1)`"
        >
          <rect
            v-for="key in row"
            :key="key.x"
            :x="key.x"
            :width="key.width"
            height="9"
            rx="1.5"
            fill="url(#keycap)"
          />
        </g>
      </g>
      <g transform="translate(316 524) rotate(-9 26 35)">
        <rect width="50" height="72" rx="24" fill="url(#alloy)" stroke="#8f9db6" stroke-width="2" />
        <path d="M25 1V34M4 36Q25 30 46 36" stroke="#070c17" stroke-width="3" fill="none" />
        <rect x="22" y="11" width="6" height="14" rx="3" fill="#6ddfff" />
      </g>
      <g transform="translate(742 495) scale(.96) rotate(5 105 60)">
        <path
          d="M13 44Q21 0 53 5L79 12H130L157 5Q190 1 199 45L211 103Q214 135 189 128L151 91Q141 99 124 90H87Q68 99 59 91L24 128Q-4 138 1 104Z"
          fill="url(#alloy)"
          stroke="#99acc9"
          stroke-width="2.5"
        />
        <path
          d="M11 92L19 49Q30 12 55 15L80 22H132L158 15Q189 12 195 52L201 92L161 68Q145 94 123 82H87Q65 94 50 68Z"
          fill="#202c42"
        />
        <circle
          v-for="x in [47, 133]"
          :key="x"
          :cx="x"
          :cy="x === 47 ? 44 : 71"
          r="18"
          fill="url(#stick)"
          stroke="#070c15"
          stroke-width="4"
        />
        <path
          d="M72 55H84V65H94V77H84V87H72V77H62V65H72Z"
          fill="#0c111d"
          stroke="#8695aa"
          stroke-width="1.5"
        />
        <circle cx="106" cy="33" r="8" fill="#95ecff" stroke="#070d1d" stroke-width="3" />
        <g stroke="#0a1120" stroke-width="4">
          <circle cx="165" cy="29" r="7" fill="#ffcf54" />
          <circle cx="165" cy="59" r="7" fill="#70ddae" />
          <circle cx="150" cy="44" r="7" fill="#59acff" />
          <circle cx="180" cy="44" r="7" fill="#fc767e" />
        </g>
      </g>
    </svg>
  </div>
</template>
<script setup>
import { QIcon } from 'quasar'
import {
  mdiArrowLeft,
  mdiPause,
  mdiRewind10,
  mdiFastForward10,
  mdiSubtitles,
  mdiCog,
  mdiFullscreen,
} from '@quasar/extras/mdi-v7'

// Key widths in standard keyboard units, including modifiers and the space bar.
const keyboard = [
  [...Array(13).fill(1), 2],
  [1.5, ...Array(12).fill(1), 1.5],
  [1.75, ...Array(11).fill(1), 2.25],
  [2.25, ...Array(10).fill(1), 2.75],
  [1.25, 1.25, 1.25, 6.25, 1.25, 1.25, 1.25, 1.25],
].map((row) => {
  let x = 0
  return row.map((units) => {
    const key = { x, width: (units * 230) / 15 - 2 }
    x += key.width + 2
    return key
  })
})

const devices = [
  ['television', 'sintel-800'],
  ['monitor', 'games-800'],
  ['laptop', 'series-800'],
  ['tablet', 'audio-320'],
  ['handset', 'phone-320'],
]
</script>
<style scoped>
.streams {
  position: relative;
  isolation: isolate;
  aspect-ratio: 1000 / 640;
  container-type: inline-size;
  background: radial-gradient(ellipse 50% 43% at 50% 60%, #1b436b, transparent 100%);
}
.streams::before {
  content: '';
  position: absolute;
  inset: 78% 0 0;
  background: radial-gradient(ellipse 50% 50%, #3e81ae66, transparent 100%);
}
.device {
  position: absolute;
  filter: drop-shadow(0 1.2cqw 1cqw #0009);
}
.device img {
  height: 100%;
  object-fit: cover;
  object-position: top;
  border: 0;
  border-radius: inherit;
  background: #080a0f;
  box-shadow:
    0 0 0 0.45cqw #080a0f,
    0 0 0 max(1px, 0.55cqw) #67788b;
}
.device::before,
.device::after {
  content: '';
  position: absolute;
  z-index: -1;
}
.television {
  width: 59%;
  aspect-ratio: 16/9;
  right: 16%;
  top: 2%;
  border-radius: 0.2cqw;
}
.television::before,
.television::after {
  bottom: -10%;
  width: 1.3%;
  height: 11%;
  background: linear-gradient(90deg, #9aaac1, #243346);
}
.television::before {
  left: 7%;
  transform: skew(-40deg);
}
.television::after {
  right: 9%;
  transform: skew(40deg);
}
.monitor {
  width: 33%;
  aspect-ratio: 16/10;
  left: 8%;
  bottom: 30%;
  border-radius: 0.4cqw;
}
.monitor img {
  border-bottom: 1.2cqw solid #263142;
}
.monitor::before {
  bottom: -25%;
  width: 38%;
  left: 31%;
  height: 26%;
  background: linear-gradient(#1b2331, #8995a6 79%, #c5ceda 80%, #414b5b);
  clip-path: polygon(36% 0, 64% 0, 67% 77%, 100% 86%, 100% 100%, 0 100%, 0 86%, 33% 77%);
}
.tablet {
  width: 24%;
  aspect-ratio: 1.42;
  left: 39%;
  bottom: 8%;
  border-radius: 1.3cqw;
}
.tablet img {
  border: 0.65cqw solid #080a0f;
}
.handset {
  width: 10%;
  aspect-ratio: 1/2.15;
  left: 60%;
  bottom: 4%;
  border-radius: 1.35cqw;
}
.handset img {
  box-shadow:
    0 0 0 0.34cqw #04060a,
    0 0 0 max(1px, 0.49cqw) #99a8bd;
}
.handset::after {
  left: 47%;
  top: 1%;
  width: 0.5cqw;
  aspect-ratio: 1;
  background: #070911;
  border-radius: 50%;
  z-index: 1;
}
.gear {
  position: absolute;
  inset: 0;
  width: 100%;
  filter: drop-shadow(0 1cqw 0.65cqw #000c);
}
.laptop {
  width: 29%;
  aspect-ratio: 1.6;
  right: 2%;
  bottom: 22%;
  border-radius: 0.7cqw 0.7cqw 0 0;
}
.laptop::after {
  inset: 100% -7% -9%;
  background: linear-gradient(#bac7db, #63758e 45%, #202839);
  border-radius: 0 0 2cqw 2cqw;
}
.laptop::before {
  top: 100%;
  left: 40%;
  width: 20%;
  height: 4%;
  border-radius: 0 0 0.4cqw 0.4cqw;
  background: #475669;
  z-index: 1;
}
.tower {
  position: absolute;
  left: 1%;
  width: 11%;
  bottom: 23%;
  height: 45%;
  background: linear-gradient(110deg, #4a576b, #222b3b 24%, #101724 65%);
  border: 0.14cqw solid #8390a3;
  border-radius: 0.6cqw;
  box-shadow:
    inset 0.2cqw 0.15cqw 0.2cqw #a7bbcd66,
    0 1cqw 1cqw #0009;
}
.tower::before {
  content: '';
  position: absolute;
  inset: 14% 40% 4% 7%;
  border-radius: 0.35cqw;
  background: repeating-linear-gradient(90deg, #080e17 0 0.28cqw, #354052 0.3cqw 0.47cqw);
  box-shadow: inset 0 0 0.75cqw #000;
}
.tower::after {
  content: '';
  position: absolute;
  top: 5%;
  left: 10%;
  width: 1.05cqw;
  aspect-ratio: 1;
  background: #132032;
  box-shadow:
    0 0 0 0.13cqw #84d7ff,
    0 0 0.65cqw #599ad7;
  border-radius: 50%;
}
.tower span {
  position: absolute;
  top: 6%;
  left: 30%;
  width: 1.2cqw;
  height: 0.38cqw;
  background: #060b14;
  box-shadow: 1.55cqw 0 #060b14;
}
.tv-player {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  padding: 1.2cqw 1.45cqw 0.85cqw;
  color: white;
  font-size: 2cqw;
  line-height: 1;
  background: linear-gradient(#000c, transparent 26%, transparent 61%, #000e);
}
.film-title,
.playback {
  display: flex;
  align-items: center;
  gap: 1cqw;
  font-weight: 600;
}
.film-title {
  font-size: 2.2cqw;
}
.timeline {
  height: 0.48cqw;
  margin-top: auto;
  position: relative;
  border-radius: 1cqw;
  background: linear-gradient(to right, #1976d2 55.4%, #ffffffa6 55.4% 68%, #ffffff54 68%);
}
.timeline::after {
  content: '';
  position: absolute;
  width: 1.25cqw;
  aspect-ratio: 1;
  border-radius: 50%;
  left: 55.4%;
  top: 50%;
  transform: translate(-50%, -50%);
  background: #1976d2;
}
.playback {
  justify-content: center;
  gap: 0.78cqw;
  padding-left: 0.7cqw;
  margin-top: 1cqw;
}
.playback span {
  font-size: 1.28cqw;
  margin: 0 0.45cqw;
}
</style>
