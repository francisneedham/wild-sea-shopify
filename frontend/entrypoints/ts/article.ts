import { type EmblaCarouselType } from 'embla-carousel';
import { createCarousel } from './utils/carousel';
import { onReady } from './utils/ready';

const galleries = new WeakMap<HTMLElement, EmblaCarouselType[]>();

function initArticleGalleries(root: ParentNode = document): void {
  root.querySelectorAll<HTMLElement>('[data-js="article-content"]').forEach(content => {
    if (galleries.has(content)) return;
    const template = content.parentElement?.querySelector<HTMLTemplateElement>('[data-js="article-carousel-template"]');
    if (!template) return;

    let run: HTMLElement[] = [];
    const flush = (): void => {
      if (run.length >= 3) {
        const fragment = template.content.cloneNode(true) as DocumentFragment;
        const track = fragment.querySelector<HTMLElement>('.wildsea-story__strip-track');
        if (track) {
          run[0].before(fragment);
          run.forEach(paragraph => track.append(paragraph));
        }
      }
      run = [];
    };

    // Only image-only paragraphs belong together; text and captions end a run.
    Array.from(content.childNodes).forEach(node => {
      if (node.nodeType === Node.TEXT_NODE && !node.textContent?.trim()) return;
      if (node instanceof HTMLElement && node.matches('p:has(> img:only-child)') && !node.textContent?.trim()) {
        run.push(node);
      } else {
        flush();
      }
    });
    flush();

    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const apis = Array.from(content.querySelectorAll<HTMLElement>('[data-carousel-owned]'))
      .map(strip => createCarousel(strip, { dragFree: true, duration: reducedMotion ? 0 : 25 }))
      .filter((api): api is EmblaCarouselType => api !== null);
    galleries.set(content, apis);
  });
}

onReady(() => initArticleGalleries());
document.addEventListener('shopify:section:load', event => {
  if (event.target instanceof HTMLElement) initArticleGalleries(event.target);
});
document.addEventListener('shopify:section:unload', event => {
  if (!(event.target instanceof HTMLElement)) return;
  event.target.querySelectorAll<HTMLElement>('[data-js="article-content"]').forEach(content => {
    galleries.get(content)?.forEach(api => api.destroy());
    galleries.delete(content);
  });
});
