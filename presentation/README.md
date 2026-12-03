# Final presentation

CIS 3370 capstone, Team Intrusion Interceptors. Presented Thursday, December 3, 2026, 3:20 PM, G014.

- **Slides (PDF):** [Intrusion-Interceptors-presentation.pdf](Intrusion-Interceptors-presentation.pdf), 13 slides
- **Editable deck:** https://claude.ai/artifact/NEfhwdzSrMo8wrdmxiGMxW

## The claim and our result

XMID-MQTT reports 99.99% Random Forest accuracy on MQTT-IoT-IDS2020 Bi-flow data with an 80/20 split (Table 2). Our rebuild scores **99.9411%** (23,767 of 23,781 test records correct). A majority-class baseline scores 72.34%.

The model is trained only on the 80% training split and scored only on the unseen 20% test split, with duplicates removed before splitting. Because training and test flows come from the same lab captures (Sparta has a single IP pair), the result measures performance within this dataset, not on new networks. See [docs/generalization-limitations.md](../docs/generalization-limitations.md).

## Live run

From an empty folder, with the five `biflow_*.csv` files in `..\mqtt-data`:

```
git clone https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone demo
cd demo
python scripts/run_demo.py --input-dir ..\mqtt-data
```

Expected output: `Accuracy: 99.9411%`.

**Recorded runs (backup):** [results/kien-dec2-verification/playback.html](../results/kien-dec2-verification/playback.html) (fresh clone of main, December 2, all eight commands passed) and the earlier [December 1 recording](../results/kien-dec1-verification/playback.html).

## Speaking order

| Slides | Speaker |
| --- | --- |
| 1 Cover, 2 Claim and comparison, 3 Every choice we had to make | Nastassja Monreal |
| 4 Data, 5 Pipeline, 6 Live run | Kien Nguyen |
| 7 Results by class, 8 The gap, 9 What 99.94% does and doesn't prove | Mia Gonzalez |
| 10 What the model relies on, 11 What would settle the gap | Yassin Khodir (Nastassja Monreal if absent) |
| 12 Who did what, 13 Summary and Q&A | Nastassja Monreal |
