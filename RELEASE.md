# When Should a Test Generator See the Code? Expected Outputs and Failure Reports in Two Language Models · v1.0.0

Standalone offline replication archive and technical supplement for the two-model test-generator code-visibility study (Qwen3.5-9B and Gemma-3-12B-IT across 35 EvalPlus MBPP+ tasks plus the preserved 28-task v1 baseline; 2,638 authenticated single-packet records). Offline replay executes all eight stages of replay_v2.py plus standalone checks.py on the scored slot records. The unpublished manuscript PDF, model weights, and private review records are excluded; independent human specification adjudication (51 of 63 evaluation tasks) remains pending.

Run `python3 -IBS reproduce.py` in the extracted repository. See manifest.json for SHA-256 checksums and NOTICE.md for reuse terms.
