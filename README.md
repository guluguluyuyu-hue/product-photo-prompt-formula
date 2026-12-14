# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/guluguluyuyu-hue/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/guluguluyuyu-hue/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty "The Product Photo Prompt Formula"
(`u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b`), repository
`guluguluyuyu-hue/product-photo-prompt-formula`.

One reusable fill-in prompt formula — every photographic decision locked as a
bracketed slot (product, angle, lens, lighting, surface, background, style,
prop) with sensible defaults, plus color-accuracy, label-legibility and
negative constraints and 1:1 / 2048px / sRGB output specs — and one filled
example (a matte sage ceramic mug). Swap only the brackets to reuse it for
any small product. The whole entry is under 780 characters and 120 words.

Run it:

```bash
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=/tmp/entry.txt python3 main.py   # local test override
```

`main.py` self-checks length, word count, slots and the filled example
before writing.

New to make.fun? Join with referral code `b55cwpv7`.
