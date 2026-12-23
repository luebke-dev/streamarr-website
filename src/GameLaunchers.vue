<template>
  <aside id="launchers" class="launchers" aria-labelledby="launchers-title">
    <div class="heading">
      <h3 id="launchers-title">{{ launchers.length }} game launchers</h3>
      <span class="preview">Preview</span>
    </div>
    <p>We’re adding a launcher menu to Games. Each player signs in with their own account.</p>
    <ul role="list">
      <li v-for="[name, icon] in launchers" :key="name">
        <QIcon :name="icon" aria-hidden="true" />
        {{ name }}
      </li>
    </ul>
    <p class="standalone">
      <QIcon :name="mdiPirate" aria-hidden="true" />
      <span>
        Compatible standalone games work too. Even the ones you ‘found’ on the high seas. It’s
        called <strong>Stream<em>arr</em></strong> for a reason.
      </span>
    </p>
  </aside>
</template>

<script setup>
import { QIcon } from 'quasar'
import {
  mdiCubeOutline,
  mdiFeather,
  mdiPirate,
  mdiViewCarouselOutline,
} from '@quasar/extras/mdi-v7'
import {
  siBattledotnet,
  siEa,
  siEpicgames,
  siGogdotcom,
  siHeroicgameslauncher,
  siItchdotio,
  siLutris,
  siRetroarch,
  siRockstargames,
  siSteam,
  siUbisoft,
} from 'simple-icons'

const launchers = [
  ['Steam', siSteam.path],
  ['Battle.net', siBattledotnet.path],
  ['GOG Galaxy', siGogdotcom.path],
  ['Epic Games Store', siEpicgames.path],
  ['EA app', siEa.path],
  ['Ubisoft Connect', siUbisoft.path],
  ['Rockstar Games Launcher', siRockstargames.path],
  ['itch.io', siItchdotio.path],
  ['Heroic', siHeroicgameslauncher.path],
  ['Lutris', siLutris.path],
  ['Prism Launcher', mdiCubeOutline],
  ['RetroArch', siRetroarch.path],
  ['ES-DE', mdiViewCarouselOutline],
  ['Pegasus', mdiFeather],
]
</script>

<style scoped>
.launchers {
  padding: clamp(1.05rem, 2.2vw, 1.8rem);
  border: 1px solid #ffffff1a;
  border-radius: 1.25rem;
  background: linear-gradient(115deg, #101c2c, #101326);
}
.heading {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.55rem 1rem;
}
h3 {
  font-size: clamp(1.25rem, 1.9vw, 1.65rem);
  letter-spacing: -0.035em;
}
.preview {
  border: 1px solid #6fe1c550;
  border-radius: 2rem;
  padding: 0.12rem 0.55rem;
  color: #81edd4;
  background: #6fe1c50d;
  font-size: 0.75rem;
  font-weight: 650;
}
p {
  max-width: none;
  font-size: 0.94rem;
  margin: 0.65rem 0 0;
  line-height: 1.5;
  text-wrap: pretty;
}
ul {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.8rem 1rem;
  padding: 0;
  margin: 1.35rem 0;
  list-style: none;
}
li {
  display: flex;
  align-items: center;
  gap: 0.72rem;
  font-size: 0.93rem;
  font-weight: 550;
  line-height: 1.3;
}
.q-icon {
  flex: none;
  font-size: 1.32rem;
  color: #9aceff;
}
.standalone {
  display: flex;
  align-items: center;
  gap: 0.85rem;
  padding-top: 1rem;
  border-top: 1px solid #ffffff20;
}
.standalone .q-icon {
  font-size: 2rem;
  color: #6fe1c5;
}
strong {
  color: #fff;
}
em {
  color: #6fe1c5;
}
@media (min-width: 730px) and (max-width: 1050px) {
  ul {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}
@media (max-width: 560px) {
  .heading {
    gap: 0.55rem;
  }
  h3 {
    font-size: clamp(1.1rem, 5.5vw, 1.25rem);
  }
  li {
    gap: 0.5rem;
    font-size: 0.86rem;
    overflow-wrap: anywhere;
  }
  .standalone {
    align-items: flex-start;
  }
}
</style>
