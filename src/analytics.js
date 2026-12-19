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
    const endpoint = new URL('https://stats.link.streamarr.luebke.dev/count')
    endpoint.searchParams.set('p', new URL(canonical).pathname)
    if (document.referrer) {
      const from = new URL(document.referrer)
      if (from.protocol === 'https:' && from.origin !== location.origin) {
        endpoint.searchParams.set('r', from.origin)
      }
    }
    void fetch(endpoint, {
      mode: 'no-cors',
      credentials: 'omit',
      cache: 'no-store',
      referrerPolicy: 'no-referrer',
      keepalive: true,
    }).catch(() => {}) // Blocked or offline analytics must not affect the page.
  }
  if (document.prerendering) document.addEventListener('prerenderingchange', count, { once: true })
  else count()
}
