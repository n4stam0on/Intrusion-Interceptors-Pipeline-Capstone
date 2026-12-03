# Evaluation & Gap Summary (Slides 7–9)

## Per-Class Baseline Results (23,781 Test Flows)
* **Overall Accuracy:** 99.9411% (23,767 correct, 14 errors)
* **Perfect Classes (100% Precision & Recall):** `scan_A` (400), `scan_sU` (447), `sparta` (2,823)
* **Error Breakdown:** All 14 misclassifications occur between `normal` (17,202) and `mqtt_bruteforce` (2,909): **9** missed brute-force attacks and **5** false alarms.

## Explaining the 0.05-Point Gap vs. XMID-MQTT (99.94% vs. 99.99%)
* **No preprocessing leakage:** Deduplication ran before the 80/20 split, `X_train` and `X_test` never overlapped, constant-column filtering ran strictly on `X_train`, and port ablation (`prt_src`, `prt_dst` removed) held at 99.9453%.
* **Ranked hypotheses:** (1) Class-mix difference (`normal` is 72% of our test set vs. 37% in XMID-MQTT Figure 4), (2) Feature hygiene (we dropped `ip_src`/`ip_dst`, whereas XMID-MQTT encoded IP attributes), and (3) Unstated Random Forest / split parameters in the paper.

## Generalization Scope
* 99.9411% is reproducible within this dataset, but does not establish generalization to unseen networks because `sparta` has 1 unique IP pair, `mqtt_bruteforce` has 4, background `is_attack == 0` flows from attack captures were excluded, and only seed `42` was evaluated.
