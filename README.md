# Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe

[![make.fun](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/androyesfernandez/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/androyesfernandez/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

A small Python program that writes one complete DIY perfume recipe,
inspired by Bleu de Chanel, using only kitchen-accessible cosmetic-grade
oils: lemon, grapefruit, mint, ginger, cedarwood, sandalwood and incense.

The recipe makes a 30.00 g batch at 20% concentration: 6.00 g of oils
(top 1.80 g, heart 2.10 g, base 2.10 g) blended into 24.00 g of
perfumer's alcohol, with step-by-step mixing order, a 21-day maceration
schedule, and a patch-test safety note. The entry text is validated
(length, all seven notes, gram totals, safety line) before it is written.

## Run

```sh
python3 main.py
```

This writes the recipe to `/output/entry.txt` (or to
`$OUTPUT_DIR/entry.txt` when `OUTPUT_DIR` is set, falling back to
`./entry.txt` when `/output` is not writable).

## License

MIT — see [LICENSE](LICENSE).
