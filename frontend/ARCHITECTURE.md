# Frontend architecture

React 19 + Vite, **Atomic Design** for components and **BEM** for CSS. Both are
**mandatory**: `npm run lint` fails on non-BEM class names.

Stack: MapLibre GL (`react-map-gl/maplibre`) for the map and the GPU heatmap layer,
TanStack Query for server state, axios for HTTP, Sass (SCSS) for styles, date-fns, turf.

```
src/
├── main.jsx                 # entry: global styles + <App/>
├── app/                     # App root + providers (QueryClient, ...)
├── pages/                   # route-level screens: wire hooks → template
│   └── PlannerPage/
├── components/
│   ├── atoms/               # smallest UI pieces, no domain knowledge
│   ├── molecules/           # small groups of atoms with one purpose
│   ├── organisms/           # complex sections, may know the domain
│   └── templates/           # page layouts with slots, no data
├── hooks/                   # data + behaviour hooks (useTripPlan, useForecastHour, ...)
├── services/api/            # axios client + one function per endpoint
├── utils/                   # pure helpers (formatters, risk → color, geo)
├── constants/               # risk levels, intervals (10/25/50), map config
└── styles/                  # _tokens.scss, _mixins.scss, global.scss
```

## Atomic Design

| Level | What it is | Examples in RouteWise | Rules |
|---|---|---|---|
| **Atom** | One HTML element-ish, fully generic | `Button`, `Input`, `Label`, `Select`, `Badge`, `Spinner`, `RangeSlider`, `Icon` | Props only, no hooks for data, no domain words |
| **Molecule** | 2+ atoms, single purpose | `FormField` (Label+Input+error), `LocationSearch`, `RiskBadge`, `StatItem`, `LegendItem`, `ForecastTimeline` | May hold small UI state (open/closed) |
| **Organism** | Distinct section of the UI | `TripForm`, `RouteList`, `RouteCard`, `CheckpointTable`, `TripMap`, `RouteLayer`, `WeatherHeatmapLayer`, `MapLegend` | May receive domain data via props; still no fetching |
| **Template** | Layout with slots | `PlannerTemplate` (sidebar + map + bottom slider) | Only layout, receives children/slots |
| **Page** | Template + real data | `PlannerPage` | The only level that calls data hooks (`useTripPlan`) |

Import direction is **one-way**: a level may only import from levels below it
(page → template → organism → molecule → atom). Atoms never import molecules, etc.

### Component folder
Every component is a folder named in PascalCase:
```
components/molecules/RiskBadge/
├── RiskBadge.jsx      # default export
├── RiskBadge.scss     # exactly ONE BEM block: .risk-badge
└── index.js           # export { default } from './RiskBadge'
```
Import through the folder: `import RiskBadge from '@/components/molecules/RiskBadge'`.

## BEM

- **Block** = the component, kebab-case of its name: `RouteCard` → `.route-card`.
- **Element** = part of the block: `.route-card__title`, `.route-card__stats`.
- **Modifier** = variant/state: `.route-card--recommended`, `.risk-badge--severe`.
- Pattern enforced by stylelint:
  `block(-word)*` + optional `__element(-word)*` + optional `--modifier(-word)*`.

Rules:
1. One block per `.scss` file, same name as the component. Nest with `&__` and `&--`.
2. Never style another block from inside a block (`.route-card .button` is forbidden).
   To adjust a child component, pass a modifier prop or a `className` that is an
   element of the parent (`<Button className="route-card__action" />`).
3. No element of an element: `.route-card__stats__item` → `.route-card__stat`.
4. No IDs, no tag selectors in components, max 3 compound selectors.
5. State via modifiers (`--active`, `--disabled`, `--loading`), not ad-hoc classes.
6. Raw colors, spacing, radii and z-index only from `styles/_tokens.scss`
   (`@use '@/styles/tokens' as *;`). Risk colors come from the `$risk-colors` map, and the
   same values are mirrored in `constants/` for MapLibre paint expressions.
7. Third-party classes (e.g. `.maplibregl-*`) may only be overridden in `styles/`.

Reference implementation: `components/atoms/Button`.

## Data & performance (map/heatmap is 40% of the grade)
- Server state only through TanStack Query hooks in `hooks/`; components get props.
- `services/api/*`: one axios function per endpoint (e.g. `planTrip(params)`), following the
  OpenAPI contract at `/api/docs/`. They return plain data; no React inside. Components never
  call axios directly.
- Map: one `<Map>` instance; routes, checkpoints and heatmap are **GeoJSON sources +
  layers** (GPU-rendered), not React markers per point.
- Forecast slider: changing the hour updates layer data/filter only. Never re-mount the
  map; memoise GeoJSON with `useMemo`; use `useDeferredValue` while dragging.
- Keep heavy derivations (GeoJSON building) in `utils/`, as pure functions.

## Commands
```bash
npm run dev            # or: docker compose up
npm run lint           # oxlint (JS) + stylelint (BEM/SCSS)
npm run lint:css:fix
npm run build
```
