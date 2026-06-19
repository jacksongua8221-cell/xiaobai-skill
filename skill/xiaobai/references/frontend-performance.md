# Frontend Performance and Architecture

Use this reference when proposing frontend architecture, especially for websites, H5, user dashboards, admin systems, and media-heavy products.

## Beginner Translation Rule

Explain terms like this:

- Lazy loading: "用到的时候再加载，不要一打开页面就把所有东西下载完。"
- Preload: "马上要用的东西提前加载。"
- Prefetch: "用户可能下一步会用的东西，浏览器空闲时偷偷先下载。"
- Gzip/Brotli: "服务器把 JS/CSS/HTML 压小再发给浏览器。"
- JS layering: "把代码拆成基础库、公共组件、业务页面，避免一个大包拖慢首屏。"
- Sprite: "把很多小图标合成一张图，减少请求。老项目常见，现在很多场景用 SVG/IconFont 更好。"

## Must-Consider Frontend Areas

1. Routing and page split.
2. Component layers.
3. API request layer.
4. State management.
5. Loading strategy.
6. Image/file strategy.
7. Caching strategy.
8. Error and empty states.
9. Mobile/responsive behavior.
10. Cost-aware optional services.

## Loading Terms

Lazy Loading:

- Use for routes, big components, below-fold images, heavy charts/editors.
- Vue example: route component imported with dynamic import.
- Do not lazy-load tiny critical UI that must appear immediately.

Preload:

- Use for critical font, hero image, first-screen CSS/JS.
- Too much preload can hurt because it competes for bandwidth.

Prefetch:

- Use for next likely page, such as dashboard after login.
- Use cautiously on mobile/low bandwidth.

Code Splitting:

- Split by route and large feature.
- Avoid one huge app bundle.

Tree Shaking:

- Import only used functions/components.
- Avoid importing full libraries when only one function is needed.

Gzip/Brotli:

- Enable on server/build host for JS, CSS, HTML, SVG, JSON.
- Brotli generally compresses better, gzip is widely supported.

Caching:

- Use hashed filenames for JS/CSS.
- Long cache for static assets with hash.
- Short/no cache for HTML entry when deployments change often.

## JS Layering / Chunk Strategy

For Vue/React business apps:

- runtime chunk: bundler/runtime code.
- vendor chunk: Vue/React, router, state, axios.
- UI library chunk: Element Plus/Ant Design/Naive UI if large.
- common chunk: shared components/utils.
- route chunks: pages split by route.
- feature chunks: heavy editor/chart/media modules loaded only when needed.

Explain to users:

"不是所有 JS 都塞一个文件。基础库单独缓存，页面代码按需加载，用户打开首页时不用下载后台全部代码。"

## Image Optimization

Default low-cost recommendations:

- Do not upload oversized PNG/JPG directly.
- Convert large PNG/JPG photos or product images to WebP before upload.
- Use correct dimensions. Do not display 4000px images inside 300px cards.
- Compress images before upload.
- Generate thumbnails for lists/cards.
- Lazy-load images below the fold.
- Use placeholder/skeleton for slow images.
- Limit upload file size in frontend and backend.

Optional enhancements:

- AVIF if supported and pipeline is ready.
- Responsive images with `srcset`.
- Server-side image resizing.
- Object storage image processing.
- CDN image acceleration.

Paid warning:

- CDN and cloud image processing cost money. Ask the user before making them required.

## Sprite / SVG / IconFont

Sprite:

- Good for many small raster icons in old or very request-sensitive projects.
- Less common for modern component apps.

SVG Icon:

- Preferred for modern single-color/multi-color vector icons.
- Clear at any size.
- Can be bundled as components.

IconFont:

- Good for many single-color icons.
- Can have font loading issues and accessibility concerns.

Recommendation:

- Use SVG icon components by default.
- Use sprite only when the project has many small PNG icons and needs request reduction.

## Requests and UX

Request techniques:

- Request interceptor: add token, language, trace id.
- Response interceptor: handle login expiry, errors, global messages.
- Concurrent requests: load independent page data together.
- Request dedupe: avoid sending same request repeatedly.
- Request cancellation: cancel old search/page requests when input changes.
- Debounce: wait until typing pauses before searching.
- Throttle: limit scroll/resize/drag frequency.

## Frontend Architecture Defaults

Vue 3 enterprise-ish default:

```txt
src/
  api/
  assets/
  components/
  composables/
  config/
  constants/
  layouts/
  router/
  stores/
  styles/
  types/
  utils/
  views/
```

For homepage + user side + admin side:

```txt
src/
  apps/
    public/
    user/
    admin/
  shared/
    api/
    components/
    utils/
```

Use whichever matches project size. Do not over-split small MVPs.

## Cost-Aware Recommendation Matrix

Must do now:

- Compress images.
- WebP for large product/media images.
- Lazy-load images/routes.
- Reasonable bundle splitting.
- Gzip/Brotli if server supports it easily.

Low-cost recommended:

- Upload file size warnings.
- Thumbnail generation.
- Mock API for UI-first development.
- Bundle analysis before launch.

Paid optional:

- CDN.
- Cloud image processing.
- Paid monitoring/analytics.
- Video transcoding service.

Do later:

- Micro frontend.
- Complex SSR unless SEO needs it.
- Advanced edge rendering.

