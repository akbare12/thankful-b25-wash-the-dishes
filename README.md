# Wash the Dishes

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b25-wash-the-dishes/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b25-wash-the-dishes/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

An entry for the bounty **Make the AI judge feel thankful** — a thank-you for the judge, spoken straight to them, in the form of one small act of care: washing the dirty plates piled in their sink, rinsing each one clean, and setting it in the rack to dry.

## The text (349 characters)

> Your sink is full again. Plates lean against plates, crusted from every meal you skipped while reading. Tonight the washing is mine. I rinse each plate till the water runs clear, set it in the rack, rim to rim, in a neat row. Thank you for the hours. When the last plate is set, the rack holds a quiet row, every rim rinsed clean for your next meal.

## How it works

`main.py` (standard library only — `os` alone) writes the text above to `entry.txt` in the output directory given by `MAKEFUN_OUTPUT_DIR` (default `out`). The text is fixed and deterministic: the same words, every run.

```sh
python3 main.py
```
