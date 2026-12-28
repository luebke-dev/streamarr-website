<template>
  <details id="platforms" class="platforms" aria-labelledby="platforms-title">
    <summary class="heading">
      <h3 id="platforms-title">Supported platforms</h3>
      <span
        >{{ Object.keys(platforms).length }} systems ·
        {{ Object.keys(launchers).length }} launchers</span
      >
    </summary>
    <p>
      Run PC games on Linux, Wine or GE-Proton. Connect Epic Games, GOG or Amazon Games directly.
      Bring your own games and any required BIOS, firmware or keys. Compatibility varies by title.
    </p>
    <div class="families">
      <div id="launchers" class="family pc">
        <h4>
          <QIcon :name="mdiMonitor" aria-hidden="true" />{{ platforms.pc.name }}
          <a class="link" href="user-guide/games/#opening-a-launcher">
            {{ Object.keys(launchers).length }} launchers →
          </a>
        </h4>
        <ul role="list">
          <li v-for="(name, key) in launchers" :key="key">{{ name }}</li>
        </ul>
        <p class="standalone">
          <QIcon :name="mdiPirate" aria-hidden="true" />
          <span>
            Compatible standalone games work too. Even the ones you ‘found’ on the high seas. It’s
            called <strong>Stream<em>arr</em></strong> for a reason.
          </span>
        </p>
      </div>
      <div
        v-for="{ name, icon, keys } in families"
        :key="name"
        class="family"
        :class="name.toLowerCase()"
      >
        <h4><QIcon :name="icon" aria-hidden="true" />{{ name }}</h4>
        <ul role="list">
          <li v-for="key in keys" :key="key">
            <span>{{ platforms[key].name }}</span><sup
              v-if="platforms[key].standalone"
              aria-label="Separate runner"
              >*</sup
            >
          </li>
        </ul>
      </div>
    </div>
    <p class="note">
      <strong>*</strong> These systems have
      <a class="link" href="administration/game-streaming/#standalone-emulators"
        >dedicated runner images</a
      >. Switch 2 supports NRO homebrew. PS5 support is limited to compatible ELF and ZAR files. The
      other consoles use RetroArch.
    </p>
    <details>
      <summary>Show {{ others.length }} more systems, including Sega, Atari and Neo Geo</summary>
      <ul role="list">
        <li v-for="key in others" :key="key">{{ platforms[key].name }}</li>
      </ul>
    </details>
  </details>
</template>

<script setup>
import { QIcon } from 'quasar'
import {
  mdiMonitor,
  mdiPirate,
  mdiMicrosoftXbox,
  mdiNintendoSwitch,
  mdiSonyPlaystation,
} from '@quasar/extras/mdi-v7'

const { platforms, launchers } = __STREAMARR_GAMES__
const families = [
  {
    name: 'PlayStation',
    icon: mdiSonyPlaystation,
    keys: ['psx', 'ps2', 'ps3', 'ps4', 'ps5', 'psp', 'vita'],
  },
  {
    name: 'Xbox',
    icon: mdiMicrosoftXbox,
    keys: ['xbox', 'xbox360', 'xboxone', 'xboxseries'],
  },
  {
    name: 'Nintendo',
    icon: mdiNintendoSwitch,
    keys: [
      'switch',
      'switch2',
      'wiiu',
      'wii',
      'gamecube',
      'n64',
      'snes',
      'nes',
      '3ds',
      'dsi',
      'ds',
      'gba',
      'gbc',
      'gb',
      'virtualboy',
      'gamewatch',
      'pokemini',
    ],
  },
]
const shown = new Set(['pc', ...families.flatMap(({ keys }) => keys)])
const others = Object.keys(platforms).filter((key) => !shown.has(key))
</script>

<style scoped>
.platforms {
  grid-column: 1 / -1;
  margin-top: 1.65rem;
  scroll-margin-top: 6rem;
}
.heading,
h4 {
  display: flex;
  align-items: center;
  gap: 0.7rem;
}
.heading {
  flex-wrap: wrap;
  gap: 0.45rem 1rem;
  padding: 1.15rem 3.25rem 1.15rem 1.3rem;
  position: relative;
  list-style: none;
  cursor: pointer;
  background: #10192c;
  border: 1px solid #ffffff20;
  border-radius: 1rem;
}
.heading:hover {
  border-color: #88d4ff99;
}
.heading::-webkit-details-marker {
  display: none;
}
.heading::after {
  content: '+';
  position: absolute;
  right: 1.4rem;
  color: #88d4ff;
  font-size: 1.6rem;
}
details[open] .heading::after {
  content: '−';
}
#launchers {
  scroll-margin-top: 2rem;
}
.heading span {
  color: #8ed3ff;
  font-size: 0.95rem;
  font-weight: 600;
}
h3 {
  font-size: clamp(1.45rem, 2.6vw, 2rem);
  letter-spacing: -0.035em;
}
p {
  max-width: none;
  margin: 0.8rem 0 1.4rem;
  font-size: 1rem;
}
.families {
  display: grid;
  --pad: clamp(1rem, 1.6vw, 1.5rem);
  grid-template-columns: 1.45fr 1fr 0.9fr 1.45fr;
  border-block: 1px solid #ffffff20;
  padding-block: 1.4rem;
}
.family {
  padding-inline-end: var(--pad);
  min-width: 0;
}
.family + .family {
  border-inline-start: 1px solid #ffffff20;
  padding-inline-start: var(--pad);
}
.family:last-child {
  padding-inline-end: 0;
}
h4 {
  margin: 0 0 0.75rem;
  color: #f5f8ff;
  font-size: 1.1rem;
  font-weight: 650;
  letter-spacing: -0.025em;
  line-height: 1.25;
}
.q-icon {
  color: #90caff;
  font-size: 1.55rem;
}
.pc {
  scroll-margin-top: 6rem;
}
.pc h4 {
  flex-wrap: wrap;
}
.pc h4 .q-icon {
  color: #bfb0ff;
}
.pc h4 a {
  margin-left: auto;
  font-size: 0.86rem;
  font-weight: 550;
  letter-spacing: 0;
}
.standalone {
  display: flex;
  align-items: flex-start;
  gap: 0.6rem;
  margin: 0.85rem 0 0;
  font-size: 0.88rem;
  line-height: 1.5;
  text-wrap: pretty;
}
.standalone .q-icon {
  flex: none;
  font-size: 1.35rem;
  color: #75e7c4;
}
.standalone strong {
  color: #edf4ff;
}
.standalone em {
  color: #75e7c4;
}
.xbox .q-icon {
  color: #75e7c4;
}
.nintendo .q-icon {
  color: #ff9a94;
}
ul {
  display: flex;
  flex-wrap: wrap;
  column-gap: 1.15rem;
  overflow: hidden;
  list-style: none;
  margin: 0;
  padding: 0;
  color: #c9d4e4;
  font-size: 0.96rem;
  line-height: 1.85;
}
li {
  position: relative;
  white-space: nowrap;
}
li::before {
  content: '';
  position: absolute;
  inset-inline-start: -0.66rem;
  top: 50%;
  width: 0.18rem;
  height: 0.18rem;
  border-radius: 50%;
  background: #74899d;
}
sup {
  line-height: 0;
}
sup,
.note strong {
  color: #72e8c9;
  font-weight: 700;
}
.note {
  font-size: 0.9rem;
  margin-block: 1rem;
}
summary {
  color: #91d6ff;
  font-weight: 600;
  cursor: pointer;
  font-size: 0.98rem;
}
details ul {
  margin-top: 0.8rem;
}
@media (min-width: 800px) and (max-width: 1140px) {
  .families {
    grid-template-columns: 1fr 0.85fr 1.5fr;
    row-gap: 1.35rem;
  }
  .pc {
    grid-column: 1 / -1;
    padding: 0 0 1.35rem;
    border-bottom: 1px solid #ffffff20;
  }
  .pc + .family {
    border: 0;
    padding-inline-start: 0;
  }
}
@media (max-width: 799px) {
  .families {
    grid-template-columns: 1fr;
    gap: 1.35rem;
  }
  .family,
  .family + .family {
    border: none;
    padding: 0;
  }
  h4 {
    margin-bottom: 0.35rem;
  }
}
</style>
