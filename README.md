# IEEE ROBIO 2026 Paper Explorer

Explore **456 papers** listed in the [official programme](https://www.robio2026.org/) for the 22nd IEEE International Conference on Robotics and Biomimetics. The conference took place December 16–20, 2026 at Empark Grand Hotel Tengchong, Yunnan, China. Paper sessions ran December 17–19. All times are local (UTC+8).

## Programme coverage

| Format | Sessions | Papers |
| --- | ---: | ---: |
| Award sessions | 2 | 20 |
| Regular sessions | 11 | 120 |
| Poster session | 1 | 316 |
| **Total** | **14** | **456** |

Award session membership describes the schedule and does not imply an award win. Poster entries include the assigned poster identifier and share the 14:00–18:00 display window on December 17. Each talk has an individual time slot. Plenary lectures and thematic forums are excluded.

The conference welcome message reports over 590 initial submissions. The exact submission total and acceptance rate are unspecified. The paper count above measures programme coverage.

## Source and verification

The 62-page conference programme digest was checked on December 27, 2026. Page 5 contains the welcome message, pages 28–40 list talks, page 41 gives the poster venue and time, and pages 42–61 list posters. The [conference homepage](https://www.robio2026.org/) links to the digest. It provides a shared source for all entries.

The build uses the printed table layout to separate paper numbers, presentation slots, titles, and authors. It verifies 456 distinct IDs and titles, 316 distinct poster numbers, and 2,248 author credits. Source spellings are preserved. All entries were cross-checked against the original text in page order. The dataset excludes abstracts, full papers, email addresses, and direct PDF links.

## Rebuild and preview

With Python 3.10 or later, run these commands in the repository directory.

```sh
python -m pip install PyMuPDF==1.27.2
python -B build.py
python -m http.server 8000
```

Open [localhost:8000](http://localhost:8000/). To use a locally saved copy of the official digest outside this directory, run `python -B build.py --digest ../program.pdf`. The default build processes the public digest in memory and writes only `data.json`.

## Using the explorer

[Open the explorer](https://gisbi-kim.github.io/robio2026-explorer/) · [All conferences](https://gisbi-kim.github.io/conference-explorers/) · [Trends](https://gisbi-kim.github.io/robio2026-explorer/#trends)

Use the search box to match every entered word across the public metadata. Choose a filter or select a name, session or chart bar to narrow the list. Copy link preserves the view and filters. Bookmarks are kept in this browser only. CSV exports all matching rows across pages.

The charts count distinct records per exact label. Names can have variants or refer to different people. Title terms are lowercased words with a common-word exclusion list. Counts reflect the indexed snapshot. They do not estimate acceptance rates.

The static frontend uses `index.html`, `style.css`, `app.js`, the APRL theme and mascot, and `data.json`. GitHub Pages serves the root of `main`. To verify a refresh, compare the total and session filters with the source, test search and bookmarks, and check that the row count of a filtered CSV matches the displayed total.
