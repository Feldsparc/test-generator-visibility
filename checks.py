"""Independent checks on scored slot records and archived summaries, without importing study code."""

from collections import defaultdict
import csv
import json
from pathlib import Path


def exact_task_sign_flip_p(pairs):
    """Exact two-sided task-clustered sign-flip permutation p-value via dynamic programming."""
    task_sums = defaultdict(int)
    for task_id, a_ok, b_ok in pairs:
        task_sums[task_id] += int(a_ok) - int(b_ok)
    nonzero = [abs(v) for v in task_sums.values() if v != 0]
    observed = abs(sum(task_sums.values()))
    if not nonzero:
        return 1.0
    dp = {0: 1}
    for d in nonzero:
        nxt = defaultdict(int)
        for s, count in dp.items():
            nxt[s + d] += count
            nxt[s - d] += count
        dp = nxt
    total = 1 << len(nonzero)
    extreme = sum(count for s, count in dp.items() if abs(s) >= observed)
    return extreme / total


def check_phase3(model_name, slots_path, expected_counts, expected_ps, drop3_blind_p=None):
    rows = json.loads(Path(slots_path).read_text(encoding="utf-8"))
    assert len(rows) == 710, f"{model_name}: expected 710 slots, got {len(rows)}"
    p3 = [r for r in rows if r["phase"] == 3]
    assert len(p3) == 200, f"{model_name}: expected 200 Phase 3 slots, got {len(p3)}"

    by_cond = defaultdict(dict)
    for r in p3:
        by_cond[r["condition"]][r["target_id"]] = (r["task_id"], bool(r["oracle_correct"]))

    targets = sorted(by_cond["VO_wrong"])
    assert len(targets) == 50
    for cond, exp_n in expected_counts.items():
        assert sorted(by_cond[cond]) == targets
        got = sum(ok for _, ok in by_cond[cond].values())
        assert got == exp_n, f"{model_name} {cond}: expected {exp_n}/50, got {got}/50"

    for cond, exp_p in expected_ps.items():
        pairs = [
            (by_cond[cond][t][0], by_cond[cond][t][1], by_cond["VO_wrong"][t][1])
            for t in targets
        ]
        got_p = exact_task_sign_flip_p(pairs)
        assert abs(got_p - exp_p) < 1e-12, f"{model_name} {cond}: expected p={exp_p}, got {got_p}"

    if drop3_blind_p is not None:
        disputed = {"Mbpp/129", "Mbpp/643", "Mbpp/725"}
        pairs = [
            (by_cond["BO_trig"][t][0], by_cond["BO_trig"][t][1], by_cond["VO_wrong"][t][1])
            for t in targets
            if by_cond["BO_trig"][t][0] not in disputed
        ]
        assert len(pairs) == 44
        got_p = exact_task_sign_flip_p(pairs)
        assert abs(got_p - drop3_blind_p) < 1e-12, f"{model_name} drop3 blind p={got_p}"


def main():
    # 1. Claims CSV schema and third-party license files
    with open("paper/v2/claims_v2.csv", encoding="utf-8", newline="") as f:
        claims = list(csv.DictReader(f))
    assert len(claims) == 28 and len(claims[0]) == 7
    for lic in (
        "third_party_licenses/LICENSE-Apache-2.0.txt",
        "third_party_licenses/LICENSE-HumanEval-MIT.txt",
        "third_party_licenses/NOTICE-MBPP-CC-BY-4.0.txt",
    ):
        assert Path(lic).is_file() and Path(lic).stat().st_size > 200, f"missing {lic}"

    # 2. Independent Phase 3 accuracy counts and exact task sign-flip permutation p-values
    check_phase3(
        "qwen35",
        "v2/runs/exp_b_qwen35/scored_slots.json",
        {"VO_wrong": 19, "BO_trig": 43, "VO_right_ctrl": 45, "VO_unrelated": 46},
        {
            "BO_trig": 9.059906005859375e-6,
            "VO_right_ctrl": 2.5033950805664062e-6,
            "VO_unrelated": 2.384185791015625e-7,
        },
    )
    check_phase3(
        "gemma3",
        "v2/runs/exp_b_gemma3/scored_slots.json",
        {"VO_wrong": 22, "BO_trig": 33, "VO_right_ctrl": 46, "VO_unrelated": 36},
        {
            "BO_trig": 0.00738525390625,
            "VO_right_ctrl": 2.562999725341797e-5,
            "VO_unrelated": 0.0050048828125,
        },
        drop3_blind_p=0.03857421875,
    )

    # 3. v2 exploratory audit headline counts and stress-test invariants
    v2a = json.loads(Path("v2/v2_exploratory_audit.json").read_text(encoding="utf-8"))
    assert v2a["prop2_weaker_boundary"]["rational_identity_checks"] == 8820
    sr = v2a["scope_reconciliation"]
    assert sr["audit_scope"]["evaluation_tasks"] == 63
    assert sr["audit_scope"]["tasks_in_planned_review"] == 51
    assert sr["exp_a"]["items"] == 37 and sr["exp_a"]["task_inputs"] == 36
    assert sr["exp_a"]["parent_prompts_with_canonicalized_reference"] == 56
    assert sr["exp_a"]["panel_a1_sibling_ref_overlap"] == []
    assert sr["exp_b"]["clean"] == 44 and sr["exp_b"]["eligible"] == 41 and sr["exp_b"]["selected"] == 35
    assert sr["exp_b"]["n_phase3_valid_ctrl_ref_equiv"] == 8

    for m in ("qwen35", "gemma3"):
        p3 = v2a["models"][m]["phase3"]
        excl = p3["sensitivity_panels"]["excl_ref_equiv_ctrl_tasks"]["contrasts"]["right_ctrl_minus_wrong"]
        assert excl["n"] == 40 and abs(excl["diff_pp"] - 52.5) < 1e-12
        st_r = p3["stress_tests"]["right"]
        assert st_r["one_case_per_task"]["scenarios"] == 32768 and st_r["one_case_per_task"]["p_ge_025"] == 0
        assert st_r["omit_any_three_tasks"]["scenarios"] == 6545 and st_r["omit_any_three_tasks"]["p_ge_025"] == 0
        assert st_r["omit_any_of_six"]["scenarios"] == 64 and st_r["omit_any_of_six"]["p_ge_025"] == 0

    g_blind = v2a["models"]["gemma3"]["phase3"]["stress_tests"]["blind"]
    assert g_blind["one_case_per_task"]["p_ge_025"] == 13888
    assert g_blind["omit_any_of_six"]["p_ge_025"] == 20

    q_del = v2a["models"]["qwen35"]["delivery"]
    g_del = v2a["models"]["gemma3"]["delivery"]
    assert q_del["v1_alert_retention"]["blind_confirm"]["sound"] == [16, 18]
    assert q_del["v1_alert_retention"]["visible_confirm"]["sound"] == [4, 18]
    assert g_del["v1_alert_retention"]["blind_confirm"]["sound"] == [5, 5]
    assert g_del["v1_alert_retention"]["visible_confirm"]["sound"] == [3, 5]
    assert q_del["candidate_decisions_27"]["blind_confirm_beats_vv_first_count"] == 15
    assert q_del["candidate_decisions_27"]["all_reclassify_vv_minus_bc_exact_fraction"] == "1/848"
    assert g_del["candidate_decisions_27"]["blind_confirm_beats_vv_first_count"] == 27

    # 4. Preserved v1 baseline causal and single-report delivery checks
    v1_ana = json.loads(Path("runs/evaluation/analysis.json").read_text(encoding="utf-8"))
    v1_tc = v1_ana["trigger_input_causal"]["bo_vs_vo_oracle_ok_itt"]
    assert v1_tc["a_count"] == 42 and v1_tc["b_count"] == 27 and v1_tc["n"] == 56
    v1_aud = json.loads(Path("v2/v1_exploratory_audit.json").read_text(encoding="utf-8"))
    srd = v1_aud["single_report_delivery"]
    assert srd["V1"]["any"] == 17 and srd["V1"]["false_alarms"] == 1
    assert srd["VV"]["any"] == 25 and srd["VV"]["first"] == 21 and srd["VV"]["mixed"] == 8
    assert abs(srd["VV"]["U1_first"] - srd["V1"]["U1_first"]) < 1e-12

    print(
        "Checked 28 claims, Phase 3 counts and exact task sign-flip p-values for Qwen3.5-9B "
        "(19/43/45/46) and Gemma-3-12B-IT (22/33/46/36), stress tests (32768/6545/64), "
        "conditional alert retention (16/18 vs 4/18; 5/5 vs 3/5), 27 candidate dispositions, "
        "and preserved v1 baseline contrasts."
    )


if __name__ == "__main__":
    main()
