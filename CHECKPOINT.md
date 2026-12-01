# Checkpoint

Implemented isolated reduced JON CE/F -> aBN1 prototype, pinned author source/data, exact subthreshold LIF integration, rate sweep and baseline/ablation/gain/time-step controls. Environment isolated in .venv. Existing Microduck untouched by all write commands.

Pending: inspect final published figure (Nature retrieval failed; PMC returned browser check; Oxford download failed certificate verification and was not bypassed), verify dataset license separately, add indirect inhibitory circuit, compare author numerical outputs, validate scheduling, inspect generated plots, complete acceptance review. No published replication success claimed. No proposal drafted.

Resume: read protocol.json, MODEL_ASSUMPTIONS.md and NEXT_STEPS.md. Check running experiment and tests, then verify the published target before modifying model scope. Preserve exploratory outputs.

Verified: run.py completed; project .venv python -m unittest test_model -v passed four tests; results/demo.png inspected. Published replication acceptance remains pending.
