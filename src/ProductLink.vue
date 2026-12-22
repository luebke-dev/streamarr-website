<template>
  <main id="content">
    <section class="intro">
      <div>
        <span class="tag">Optional service · In development</span>
        <h1>Streamarr <em>Link</em></h1>
        <p>
          Stream movies, shows, music, audiobooks and games from home. Link relays your streams,
          lets you sign in to Streamarr apps by QR code and backs up your settings.
        </p>
        <p class="promise">All Streamarr features will always be free to self-host.</p>
        <div class="actions">
          <a class="primary" href="#pricing">Pilot &amp; pricing</a>
          <a class="outline" href="#features">Explore Link</a>
        </div>
      </div>
      <figure>
        <div class="phone-screen">
          <img
            :src="preview + '-800.webp'"
            :srcset="preview + '-800.webp 800w, ' + preview + '-1600.webp 1600w'"
            sizes="(max-width: 850px) 90vw, 48vw"
            alt="A game and a TV episode playing together in the Streamarr Android app"
            fetchpriority="high"
          />
        </div>
        <div class="route" aria-hidden="true">
          <span>Home server</span><i></i><strong>Link relay</strong><i></i><span>Your phone</span>
        </div>
        <figcaption>A game and a show, streaming from the same server.</figcaption>
      </figure>
    </section>
    <section id="features" class="automation">
      <div>
        <span class="tag">Media &amp; game relay</span>
        <h2>Stream <em>away from home.</em></h2>
        <p>
          Link carries media over an encrypted HTTPS connection. For games, it can also relay
          video, sound and controller input when a direct connection fails.
        </p>
      </div>
      <ol class="workflow">
        <li>
          <b>Connect your server.</b> Sign in from Admin → Streamarr Link, compare the server
          fingerprint and confirm the account. Your household keeps its existing Streamarr profiles
          and permissions.
        </li>
        <li>
          <b>Choose what to enable.</b> Switch on remote access for your library and the TURN
          relay for games independently. Your own TURN server takes priority if configured.
        </li>
        <li>
          <b>See what you use.</b> Check the connection status and six months of estimated outgoing
          Link traffic. Direct streams and your own relay stay out of the totals.
        </li>
      </ol>
    </section>
    <section class="roadmap" id="services">
      <div>
        <span class="tag">Media relay · Remote access</span>
        <h3>Your library away from home</h3>
        <p>
          Watch movies and shows, play music or pick up an audiobook through your server’s Link
          address. Link relays the encrypted HTTPS connection without opening a port at home.
          Your server still checks who can watch or listen.
        </p>
      </div>
      <div>
        <span class="tag">Preview · Encrypted backups</span>
        <h3>Keep your settings and watch history</h3>
        <p>
          Back up your accounts, preferences and library metadata on demand or every night. Your
          server encrypts each backup before upload. Keep your recovery key to restore any of the
          last three backups.
        </p>
        <p>
          <strong>No media files are uploaded.</strong> Your movies, shows, music, books, audiobooks
          and games stay on your server, including copyrighted titles.
        </p>
      </div>
    </section>
    <section id="easy-login" class="automation">
      <div>
        <span class="tag">Easy Login · Streamarr apps</span>
        <h2>Scan to sign in to <em>your server.</em></h2>
        <p>
          Once your admin registers the server with Link, sign in to a Streamarr app with a QR
          code. It works with your existing local or OpenID Connect account. Only the server
          owner needs a Link account.
        </p>
      </div>
      <ol class="workflow">
        <li>
          <b>Open Streamarr on the new device.</b> Choose <strong>Sign in with QR code</strong>.
        </li>
        <li>
          <b>Scan it in Streamarr.</b> On your signed-in phone, open
          <strong>Settings → My Devices</strong> and select <strong>Sign in a device with QR</strong>.
        </li>
        <li>
          <b>Check all six digits.</b> Approve only if both screens match. Your server signs you
          in without asking for your password on the new device.
        </li>
      </ol>
    </section>
    <section id="pricing">
      <div>
        <span class="tag">Pilot &amp; pricing</span>
        <h2>Free for <em>everyone</em> during the pilot.</h2>
        <p>
          Every account gets the full Streamarr Link plan automatically until we end the pilot.
          We’ll let you know in advance. You’ll then switch to free Link Base unless you choose
          a paid plan. Public registration is still closed.
        </p>
      </div>
      <div class="rates">
        <table aria-describedby="allowance">
          <caption>Plans and prices after the pilot · One server, all your profiles</caption>
          <thead>
            <tr>
              <th scope="col">Feature</th>
              <th scope="col">Link Base</th>
              <th scope="col">Streamarr Link</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row">Price</th>
              <td><strong>Free</strong></td>
              <td><strong>€7.50</strong> / month<br />or €75 / year</td>
            </tr>
            <tr>
              <th scope="row">Easy Login <span>QR sign-in for apps</span></th>
              <td>Included</td><td>Included</td>
            </tr>
            <tr>
              <th scope="row">Android push <span>Firebase bridge</span></th>
              <td>Included</td><td>Included</td>
            </tr>
            <tr>
              <th scope="row">Monthly relay <span>Media and games</span></th>
              <td><strong>50 GB</strong></td><td>To be set after the pilot</td>
            </tr>
            <tr>
              <th scope="row">Encrypted backups</th>
              <td>Not included</td><td>Last 3 backups</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p class="terms" id="allowance">
        Link Base shares 50 GB across HTTPS and game relay traffic per server each UTC month.
        At 50 GB, relaying pauses until the next month. Easy Login and push notifications stay
        free. Direct connections don’t count. Prices include VAT. No automatic overage charges.
      </p>
    </section>
    <section id="install">
      <span class="tag">Open source · Always free to self-host</span>
      <h2>Run it all <em>yourself.</em></h2>
      <p>
        Host Streamarr on your hardware, use your own domain and TURN server, and keep local
        backups. Streaming, downloads, automation, AI features and MCP all work independently of
        Link. You only pay for infrastructure or third-party services you choose.
      </p>
      <div class="actions">
        <a class="primary" href="../#install">Install Streamarr</a>
        <a class="outline" href="../getting-started/installation/#your-own-turn-server"
          >Use your own TURN server</a
        >
      </div>
    </section>
  </main>
</template>
<script setup>
const preview = '../assets/screenshots/previews/rdr-android-pip'
</script>
<style scoped src="./link.css"></style>
