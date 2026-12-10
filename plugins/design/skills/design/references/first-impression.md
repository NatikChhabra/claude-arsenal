# First impression, micro-details and the speed gate

Use when: a site, landing page, waitlist, app shell, README hero or launch film is about to ship. Proved on a pre-launch site (Dec 2026): the page passed every checker and still lagged on the owner's PC, lacked a favicon, and read as a generic startup in the first seconds. Checkers prove the absence of mistakes; this file is the presence check.

## 1. First-impression gate (blind, 5 seconds)

A separate model with no brief and no build notes gets only a 5-second look (a screenshot at 1440x900 and one at 390x844, first screen, no scroll) and answers in writing:

1. What is this? (one sentence)
2. Who is it for?
3. Would you join or sign up, and why? Name the one thing that would make you.
4. What looks like every other startup page?

Pass: answers 1 and 2 match the real product and audience, answer 3 names a concrete reason, and answer 4 lists nothing the build can still fix. A wrong answer to 1 or 2 is a rebuild of the first screen, not a copy tweak.

**Dead-startup audit (the same reviewer, second pass).** List every generic element: stock hero layout, three icon cards, gradient blob, "trusted by" row with no real logos, vague claim, empty testimonial slot, template footer. Each one is replaced by something only this product has (a real number, real output, a real dated deadline) or deleted. An element that "could be on anyone's page" fails.

## 2. Micro-details checklist (tick every row, name the file or selector)

- Favicon: SVG with a dark-tab variant (`prefers-color-scheme`), 32px ICO fallback, 180px apple-touch-icon; a page with no favicon request answering 404 fails.
- Tab title: product plus the point, under about 60 characters, on every page including the 404.
- `::selection` in the accent with readable ink; `caret-color`; scrollbar themed (`color-scheme`, `scrollbar-color`).
- Focus rings visible and on-brand on every control; cursor states: pointer on clickable, text on inputs, `not-allowed` on disabled.
- Tabular figures (`font-variant-numeric: tabular-nums`) on every number that changes or lines up.
- Real quotes and apostrophes, no straight `'` in prose; no em or en dashes in copy.
- Widows and orphans: `text-wrap: balance` on headings, `pretty` on paragraphs; no one-word last lines.
- Autofill styled (`:-webkit-autofill` background and text colour match the field), `autocomplete` and `inputmode` set.
- Loading, empty, error and success states exist for every async thing; copy buttons say "Copied" for 2 seconds.
- Print CSS: nav and animation off, end states shown, link URLs in print.
- 404 designed in the brand voice, real 404 status, links home.
- Confirmation email (waitlist, receipt): plain, short, from a human name, one link, nothing that reads as a template.
- OG and social cards: 1200x630, real product, readable at thumbnail size, correct per page.
- Alt text on every informative image; decorative ones `alt=""`; `lang`, `theme-color`, `color-scheme` set.

## 3. Speed gate (real conditions, not the dev machine)

1. **Real-speed scroll recording.** Record the page scrolled at a normal human pace (about 600 px/s) and play the recording back at real speed. Fix any visible stutter, layout jump or late reveal before deploy. Stills and the inspector do not catch this.
2. **CPU-throttled perf check.** Run the page at 4x, then 6x CPU throttle (DevTools `Emulation.setCPUThrottlingRate`). Budgets: LCP at load under 2.5 s, CLS under 0.1, long-task total under 600 ms, 95th-percentile frame under 50 ms during any autoplay or scroll scene, worst frame under 150 ms. A page that is smooth only on the build machine fails. Read LCP at load; later scripted scenes are not load.
3. Heavy scenes (3D, canvas, large blur) get a lighter variant keyed to `prefers-reduced-motion` and to a slow-frame detector, and pause when off screen.

## 4. Waitlist versus login form check

A waitlist or signup form must not look or autofill like a login. Check: field is `type=email` with `autocomplete="email"` and no password field; the button says what happens ("Get the Windows build first"), not "Sign in"; the confirmation line says what to expect and when; password managers do not offer to save a login. A form that says "log in" on a pre-launch page loses signups.

## 5. Logo rule

Until the brand is known to the audience, always ship the mark together with the wordmark. A bare minimal symbol is for after recognition (the Puma logic). The lockup must read as the product's domain at a glance.

## 6. Review cap

One review by the top model plus one fresh blind review, then ship. More passes only when the blind review fails a named row, and then only on that row. Model scores never gate a film or a site first impression; the blind answers in section 1 and the owner's own look do.
