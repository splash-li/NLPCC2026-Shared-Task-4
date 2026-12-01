# Visual assets

- `hero.svg` / `hero.png`: repository cover, designed for this project; diagram is conceptual, not a performance curve.
- `benchmark-teaser.png`: original teaser from the final overview paper.
- `final-results.png`: generated from root `results.csv`; all valid competition entries, official order.
- `baseline-comparison.png`: generated from `baseline-bboard.csv`, transcribed from the final paper's unified organizer baseline table (2026 B-board). These are organizer experiments, not participant scores.
- `nlpcc-official-task.png`: browser screenshot of the [official Task 4 page](http://tcci.ccf.org.cn/conference/2026/shared-tasks/#task-4), captured 2026-12-01.
- `organizer-certificate.png`: upright color preview rendered from the supplied certificate; the rotated PDF is under `papers/`.

Rebuild both result charts with `python scripts/build_visuals.py` (matplotlib). Figures display rounded values; competition ranks follow unrounded official results.
