#!/usr/bin/env python3
"""Create a standard problem workspace for model discovery.

Usage:
    python 工作流_模型发现/scripts/create_problem_workspace.py --name 2022A
    python 工作流_模型发现/scripts/create_problem_workspace.py --name 2022A --root problems

Requires Python 3.10+.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = BASE_DIR / "templates"
SAFE_NAME_RE = re.compile(r"^[A-Za-z0-9_\-.\u4e00-\u9fff]+$")
WINDOWS_FORBIDDEN_CHARS = set('<>:"|?*')


FILES = {
    "README.md": "problem_scaffold.md",
    "RUN_STATE.md": "run_state.md",
    "01_problem_understanding/task_breakdown.md": "task_breakdown.md",
    "02_research/web_research.md": "web_research.md",
    "02_research/domain_methods.md": "domain_methods.md",
    "02_research/modern_methods.md": "modern_methods.md",
    "02_research/past_problem_hints.md": "past_problem_hints.md",
    "03_data_probe/data_probe.md": "data_probe.md",
    "04_model_versions/model_hypothesis_pool.md": "model_hypothesis_pool.md",
    "04_model_versions/v00_naive_baseline/README.md": "model_version_README.md",
    "04_model_versions/v00_naive_baseline/model_spec.md": "model_spec.md",
    "04_model_versions/v00_naive_baseline/experiment_log.md": "experiment_log.md",
    "04_model_versions/v00_naive_baseline/results.md": "results.md",
    "05_comparison/model_scoreboard.md": "model_scoreboard.md",
    "05_comparison/ablation_report.md": "ablation_report.md",
    "05_comparison/sensitivity_report.md": "sensitivity_report.md",
    "05_comparison/failure_cases.md": "failure_cases.md",
    "06_final_model/final_model.md": "final_model.md",
    "06_final_model/why_this_model.md": "why_this_model.md",
    "06_final_model/reproducibility_check.md": "reproducibility_check.md",
    "06_final_model/limitations.md": "limitations.md",
    "07_explain_interface/version_summary_for_teaching.md": "version_summary_for_teaching.md",
    "07_explain_interface/key_decision_points.md": "key_decision_points.md",
    "07_explain_interface/common_wrong_paths.md": "common_wrong_paths.md",
    "08_agent_runs/README.md": "agent_runs_README.md",
    "09_merge/merge_report.md": "merge_report.md",
}


DIRS = [
    "00_input/attachments",
    "01_problem_understanding",
    "02_research",
    "03_data_probe/scripts",
    "03_data_probe/figures",
    "04_model_versions/v00_naive_baseline/code",
    "04_model_versions/v00_naive_baseline/outputs",
    "05_comparison",
    "06_final_model",
    "07_explain_interface",
    "08_agent_runs",
    "09_merge",
]


def validate_problem_name(name: str) -> None:
    if not name or name.strip() != name:
        raise ValueError("Problem name must be non-empty and cannot have leading/trailing spaces.")
    path = Path(name)
    if path.is_absolute() or ".." in path.parts or "/" in name or "\\" in name:
        raise ValueError("Problem name must be a single safe directory name, not a path.")
    if any(ch in WINDOWS_FORBIDDEN_CHARS for ch in name):
        raise ValueError(f"Problem name contains forbidden Windows path characters: {''.join(sorted(WINDOWS_FORBIDDEN_CHARS))}")
    if not SAFE_NAME_RE.match(name):
        raise ValueError("Problem name may only contain letters, digits, Chinese characters, '_', '-', and '.'.")


def check_templates() -> None:
    missing = sorted(
        str(TEMPLATE_DIR / template_name)
        for template_name in set(FILES.values())
        if not (TEMPLATE_DIR / template_name).exists()
    )
    if missing:
        raise FileNotFoundError("Missing template files:\n" + "\n".join(missing))


def add_metadata(content: str, problem_name: str) -> str:
    metadata = f"\n\n---\n\n> 工作区：{problem_name}\n> 生成来源：工作流_模型发现/scripts/create_problem_workspace.py\n"
    return content.rstrip() + metadata + "\n"


def write_from_template(target: Path, template_name: str, problem_name: str, overwrite: bool) -> None:
    if target.exists() and not overwrite:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    template_path = TEMPLATE_DIR / template_name
    content = template_path.read_text(encoding="utf-8")
    target.write_text(add_metadata(content, problem_name), encoding="utf-8")


def create_workspace(name: str, root: Path, overwrite: bool = False) -> Path:
    validate_problem_name(name)
    check_templates()

    root = root.resolve()
    problem_dir = (root / name).resolve()
    if root != problem_dir and root not in problem_dir.parents:
        raise ValueError("Resolved workspace path escapes the requested root directory.")

    problem_dir.mkdir(parents=True, exist_ok=True)

    for rel_dir in DIRS:
        (problem_dir / rel_dir).mkdir(parents=True, exist_ok=True)

    for rel_file, template_name in FILES.items():
        write_from_template(problem_dir / rel_file, template_name, name, overwrite)

    return problem_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a CUMCM model-discovery workspace.")
    parser.add_argument("--name", required=True, help="Safe workspace name, e.g. 2022A or 2017B_photo_pricing")
    parser.add_argument(
        "--root",
        default=str(BASE_DIR.parent / "problems"),
        help="Root directory for problem workspaces. Default: <CMC>/problems, sibling to 工作流_模型发现.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing scaffold files. Warning: this can overwrite notes and experiment logs.",
    )
    args = parser.parse_args()

    try:
        root = Path(args.root).resolve()
        workspace = create_workspace(args.name, root, args.overwrite)
    except Exception as exc:  # noqa: BLE001 - command line tool should print friendly errors
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    print(f"Created workspace: {workspace}")
    print("Put problem files under 00_input/ and start with 01_problem_understanding/task_breakdown.md")


if __name__ == "__main__":
    main()
