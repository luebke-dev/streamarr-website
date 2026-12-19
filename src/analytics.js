// Use only the static page identity. Never send the browser URL, title or search terms.
const canonical = document.querySelector('link[rel="canonical"]')?.href
if (
  location.origin === 'https://streamarr.luebke.dev' &&
  canonical?.startsWith(location.origin + '/') &&
  navigator.doNotTrack !== '1' &&
  navigator.globalPrivacyControl !== true &&
  !navigator.webdriver &&
  window.top === window
) {
  const count = () => {
    const page = new URL(canonical)
    const payload = {
      website: '8caee7d5-7382-4ba1-a2f0-673049ea94dc',
      hostname: page.hostname,
      url: page.pathname,
    }
    if (document.referrer) {
      const from = new URL(document.referrer)
      if (from.protocol === 'https:' && from.origin !== location.origin) {
        payload.referrer = from.origin
      }
    }
    void fetch('https://stats.link.streamarr.luebke.dev/api/send', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type: 'event', payload }),
      credentials: 'omit',
      cache: 'no-store',
      referrerPolicy: 'no-referrer',
      keepalive: true,
    }).catch(() => {}) // Blocked or offline analytics must not affect the page.
  }
  if (document.prerendering) document.addEventListener('prerenderingchange', count, { once: true })
  else count()
}
