// Run with headless Chrome listening on 9346 and Shopify preview on 9292.
import assert from 'node:assert/strict';
const tabs = await (await fetch('http://127.0.0.1:9346/json/list')).json();
const socket = new WebSocket(tabs[0].webSocketDebuggerUrl);
await new Promise(resolve => socket.addEventListener('open', resolve, { once: true }));
let sequence = 0;
const pending = new Map();
socket.onmessage = event => {
  const message = JSON.parse(event.data);
  if (!message.id) return;
  const { resolve, reject } = pending.get(message.id);
  pending.delete(message.id);
  message.error ? reject(message.error) : resolve(message.result);
};
const send = (method, params = {}) => new Promise((resolve, reject) => {
  const id = ++sequence;
  pending.set(id, { resolve, reject });
  socket.send(JSON.stringify({ id, method, params }));
});
const evaluate = async expression => {
  const result = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
  assert(!result.exceptionDetails, JSON.stringify(result.exceptionDetails));
  return result.result.value;
};
const pause = ms => new Promise(resolve => setTimeout(resolve, ms));
try {
  await send('Page.enable');
  await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });
  await send('Page.navigate', { url: 'http://127.0.0.1:9292/blogs/news/djibouti-a-week-of-shore-fishing-amp-explosive-gt-action' });
  for (let attempt = 0; attempt < 60; attempt++) {
    if (await evaluate('document.querySelectorAll(".wildsea-story__strip").length === 3')) break;
    await pause(200);
  }
  assert.deepEqual(await evaluate('[...document.querySelectorAll(".wildsea-story__strip-track")].map(track => track.children.length)'), [3, 3, 5]);
  assert.equal(await evaluate('document.querySelectorAll("[data-js=article-content] img").length'), 16);
  for (const width of [1440, 390]) {
    await send('Emulation.setDeviceMetricsOverride', { width, height: 900, deviceScaleFactor: 1, mobile: width < 760 });
    await pause(400);
    const geometry = await evaluate(`({ overflow: document.documentElement.scrollWidth > innerWidth,
      strips: [...document.querySelectorAll('.wildsea-story__strip')].map(strip => ({
        x: strip.getBoundingClientRect().x, width: strip.getBoundingClientRect().width,
        height: strip.querySelector('p').getBoundingClientRect().height,
        static: strip.hasAttribute('data-carousel-static')
      })) })`);
    assert(!geometry.overflow);
    for (const strip of geometry.strips) {
      assert(Math.abs(strip.x) < 1 && Math.abs(strip.width - width) < 1);
      assert.equal(strip.height, width < 760 ? 280 : 420);
      assert(!strip.static);
    }
    // Repeated navigation must keep wrapping, with both directions available.
    for (let step = 0; step < 12; step++) {
      await evaluate('document.querySelector("[data-carousel-next]").click()');
      await pause(35);
      assert(await evaluate('[...document.querySelectorAll(".wildsea-story__strip button")].every(button => !button.disabled)'));
    }
    console.log(`${width}px: full bleed, fixed height, loop navigation passed`);
  }
  const fixtures = await evaluate(`(() => {
    const section = document.createElement('div');
    const template = document.querySelector('[data-js="article-carousel-template"]').cloneNode(true);
    const content = document.createElement('div');
    content.dataset.js = 'article-content';
    const photo = '<p><img src="data:," alt="test"></p>\\n';
    content.innerHTML = photo + '<p>One</p>' + photo.repeat(2) + '<p>Two</p>' + photo.repeat(3) + '<h2>Break</h2>' + photo.repeat(2) + '<p>Caption<img src="data:," alt="captioned"></p>' + photo;
    section.append(content, template);
    document.querySelector('main').append(section);
    section.dispatchEvent(new Event('shopify:section:load', { bubbles: true }));
    section.dispatchEvent(new Event('shopify:section:load', { bubbles: true }));
    const result = {
      strips: content.querySelectorAll('.wildsea-story__strip').length,
      slides: content.querySelector('.wildsea-story__strip-track').children.length,
      loose: content.querySelectorAll(':scope > p:has(> img)').length,
      images: content.querySelectorAll('img').length,
      caption: content.textContent.includes('Caption'),
    };
    section.dispatchEvent(new Event('shopify:section:unload', { bubbles: true }));
    section.remove();
    return result;
  })()`);
  assert.deepEqual(fixtures, { strips: 1, slides: 3, loose: 7, images: 10, caption: true });
  console.log('1/2/3-image thresholds, text/caption boundaries, idempotent section reload passed');
} finally {
  socket.close();
}
