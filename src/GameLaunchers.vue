<template>
  <aside id="launchers" class="launchers" aria-labelledby="launchers-title">
    <h3 id="launchers-title">{{ Object.keys(launchers).length }} game launchers</h3>
    <p>
      Open <a class="link" href="user-guide/games/#opening-a-launcher">Games → Launchers</a>.
      Connect Epic Games, GOG or Amazon Games directly, or open a launcher such as Steam or
      Battle.net. Install a game and find it under <strong>My installed games</strong>.
    </p>
    <ul role="list">
      <li v-for="(name, key) in launchers" :key="key">
        <QIcon :name="icons[key] || mdiGamepadVariantOutline" aria-hidden="true" />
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
import { mdiCubeOutline, mdiGamepadVariantOutline, mdiPirate } from '@quasar/extras/mdi-v7'
import { fabAmazon } from '@quasar/extras/fontawesome-v6'
import {
  siBattledotnet,
  siEa,
  siEpicgames,
  siGogdotcom,
  siItchdotio,
  siRockstargames,
  siSteam,
  siUbisoft,
} from 'simple-icons'

const { launchers } = __STREAMARR_GAMES__
const icons = {
  steam: siSteam.path,
  battlenet: siBattledotnet.path,
  gog: siGogdotcom.path,
  epic: siEpicgames.path,
  amazon: fabAmazon,
  'ea-app': siEa.path,
  'ubisoft-connect': siUbisoft.path,
  'rockstar-games-launcher': siRockstargames.path,
  itchio: siItchdotio.path,
  prismlauncher: mdiCubeOutline,
}
</script>

<style scoped>
.launchers {
  padding: clamp(1.05rem, 2.2vw, 1.8rem);
  border: 1px solid #ffffff1a;
  border-radius: 1.25rem;
  background: linear-gradient(115deg, #101c2c, #101326);
}
h3 {
  font-size: clamp(1.25rem, 1.9vw, 1.65rem);
  letter-spacing: -0.035em;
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
