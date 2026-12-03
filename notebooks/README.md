# Notebooks

The implemented experiment uses **MQTT-IoT-IDS2020 Bi-flow**, not UNSW-NB15.
Its executable pipeline is in [`src/`](../src/) and the full recorded entry
point is [`scripts/run_demo.py`](../scripts/run_demo.py). Five previously
proposed analysis notebooks were never implemented and are not final deliverables.

[`verify_pr46_colab.ipynb`](verify_pr46_colab.ipynb) is the historical independent
review notebook for **PR #46's exact head**, with **six tests**. It checks hashes
and 95,120 train / 23,781 test / 27 features. It does not train RF or test today's
integrated main, whose suite has **16 tests**. Enter the actual reviewer's name,
run all cells in an institution-permitted runtime, and attach the resulting
evidence ZIP and exact commit to #19. A blocked attempt is not a pass.
AI/author execution is not independent teammate verification.
Mia Gonzalez ran this notebook in Google Colab on December 2 and posted the
output and commit evidence to #19.

For current-main setup and data/RF/SHAP/LIME execution, follow
[`environment setup`](../docs/environment-setup.md) and
[`current demo instructions`](../docs/dataset-demo.md). No notebook is required
for command-line reproduction.
