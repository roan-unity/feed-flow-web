# screens/

Real app captures used as the site's art (never mock-ups).

## Localized screens: `screens/<lang>/`

One folder per site language slug: `es pt fr de it nl pl sv no da fi` (`no` = Norwegian Bokmal, the slug the site already uses).
Inside, the English relative path is mirrored with the same basename and sizes, so a page swaps `screens/how/log-720.webp`
for `screens/<lang>/how/log-720.webp` and nothing else changes:

| English | Localized |
|---|---|
| `screens/how/<name>-{360,720}.webp` | `screens/<lang>/how/<name>-{360,720}.webp` |
| `screens/<name>-{360,720}.webp` (flowcast, growth-report, health-allergens, report-detail) | `screens/<lang>/<name>-{360,720}.webp` |
| `screens/vitamin-d-detail-{450,900}.webp` | `screens/<lang>/vitamin-d-detail-{450,900}.webp` |
| `screens/formula/<name>-{360,720}.webp` (composed store plates with an English headline) | `screens/<lang>/formula/<name>-{360,720}.webp` = the phone frame only, no headline |
| none yet (1.68 screens: sleep, diapers, nursing, Today, activity feed) | `screens/<lang>/new/<name>-{360,720}.webp` |

Each `screens/<lang>/manifest.json` maps every English file to its localized file (`null` = not captured for that language).
Fallback rule for a page engine: if the localized file is missing or `null`, use the English file.

## How they were made

Captured from the 1.68.1 line (`integration/924`, build 924) in the iOS 26 simulator, iPhone 17, 1206x2622, Ocean theme,
demo baby Theo (Maya for the allergen page), app language and region set per language, then resized (LANCZOS) to 360 / 720 px
wide, WebP quality 78. Nothing is drawn or retouched. Clock pinned to 20 Nov 2026 15:30 (15:42 bottle, night frames 21:30 / 06:20 / 07:30).
Milk in ml everywhere; 12-hour clock for `es` (Mexico), 24-hour for the others.
