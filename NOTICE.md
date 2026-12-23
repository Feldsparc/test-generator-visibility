# Terms and attribution

The [MIT license](LICENSE) covers original software and its documentation.
Terry Tata licenses original text, figures and research materials under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent of
rights held. Credit the author, link the license and indicate changes.
Third-party terms and the exceptions below take precedence.

This replication archive redistributes selected task subsets, reference solutions, and candidate implementations from the following third-party benchmarks. Their respective licenses and notices apply to those files and are included verbatim in `third_party_licenses/` inside `replication/test-generator-visibility.zip`:

- **EvalPlus (`MBPP+` v0.2.0, `HumanEval+` v0.1.10, and selected entries from EvalPlus LLM-generated Python solution archives)** — licensed under the Apache License 2.0 (`third_party_licenses/LICENSE-Apache-2.0.txt`).
- **OpenAI `HumanEval`** (upstream source of HumanEval+ prompts and reference implementations) — licensed under the MIT License (`third_party_licenses/LICENSE-HumanEval-MIT.txt`).
- **Google `MBPP` (Mostly Basic Python Problems)** (upstream source of MBPP+ prompts and reference implementations) — licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (`third_party_licenses/NOTICE-MBPP-CC-BY-4.0.txt`). Study modifications to upstream tasks consist of AST canonicalization of candidate and reference code for matched controls, explicit input-contract guards distinguishing Python `bool` from `int`, and empty-outer-list contract tightening on `Mbpp/418` and `Mbpp/805`.

The 2,638 single-packet prompts, raw model replies, and receipts are experimental observations collected offline under process isolation. No investigator conversations, private review records, model weights, runtime binaries, or TeX distributions are bundled. Historical inference used:

- [llama.cpp b13171](https://github.com/ggml-org/llama.cpp/releases/tag/b13171) (MIT License, ggml authors; macOS arm64 `llama-completion` SHA-256 `3c190feb33577352ec6035943d9b2efab868ae3369b0fc73796ea8593bce763c`).
- [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) (Apache-2.0; [Unsloth Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/3885219b6810b007914f3a7950a8d1b469d598a5), SHA-256 `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`).
- [Gemma-3-12B-IT](https://huggingface.co/google/gemma-3-12b-it) (subject to the Gemma Terms of Use; [Unsloth Q4_K_M](https://huggingface.co/unsloth/gemma-3-12b-it-GGUF/tree/d15e4c7dc21dc55d56bf8549db57a71ad8a2a35d), SHA-256 `15b8fd9d8672cd4240c178c217ca781409291f34e353d2e913b29c7602ceb3ff`).

Obtain model weights and inference runtimes separately under their own terms.

### Public-edition packaging adjustments

To publish cleanly without exposing ephemeral machine paths or internal tracking metadata, this public replication archive applies the following mechanical adjustments relative to the private working checkout:

1. Ephemeral `workspace` names and process IDs (`pid`) are omitted from the 2,274 archived `execution.json` receipts, and the corresponding `exec_sha256` entries in the 9 `ledger.jsonl` files and `ledger_sha256` entries in the 3 v1 `COMPLETE.json` files are refreshed to match these public receipts.
2. Archived `stderr.log` files are stored as `stderr.txt`, and the corresponding filename strings in `collect.py`, `v2/collect_v2.py`, `score.py`, and `test_study.py` are updated accordingly. In 18 verbose-prompt `stderr.txt` logs from `HumanEval/134`, two split byte-level BPE token fragments of a docstring Unicode arrow character are decoded with Unicode replacement characters (`U+FFFD`) for strict UTF-8 compliance, with their corresponding `stderr_sha256` entries updated in `execution.json` and `runs/evaluation/ledger.jsonl`. All other `stderr.txt` files retain identical bytes.
3. Internal laboratory tracking IDs, private review file paths, and one private repository commit hash are removed from `PROTOCOL.md`, `v2/PROTOCOL_V2.md`, `paper/v2/FREEZE_MAP.md`, and `paper/v2/build_v2_assets.py`; two hyphenated phrases in `paper/v2/body_v2.tex` are unhyphenated; the author byline in `paper/v2/manuscript_v2.tex`, `paper/v2/supplement_v2.tex`, and the public `supplement/supplement.pdf` is set to Terry Tata; and `third_party_licenses/` is added.
4. The archived `FROZEN.json` and `v2/FROZEN.json` manifests preserve the original preregistration digests recorded on the private checkout prior to the filename and metadata adjustments above.

No experimental prompts, candidate implementations, benchmark inputs, raw model outputs, scoring rules, exact rational proofs, or numerical results were altered. All archive digests establish internal consistency of this public edition.
