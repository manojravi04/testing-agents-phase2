"""Strategy-coordinated software testing agent."""

import json
import shlex
from pathlib import Path

import yaml
from minisweagent.agents.default import DefaultAgent

from student.strategies.static_analysis import analyze_source
from student.strategies.selector import build_test_plan


def _get_project_analysis(env, package):
    """Analyze Python files only inside the target package."""
    package_path = shlex.quote(package)

    result = env.execute({
        "command": (
            f"find {package_path} -type f -name '*.py' "
            "-not -path '*/__pycache__/*' "
            "-not -path '*/tests/*' "
            "-not -path '*/test_*' "
            "| head -40"
        )
    })

    output = result.get("output", "")
    filenames = [
        line.strip()
        for line in output.splitlines()
        if line.strip().endswith(".py")
    ]

    analyses = []

    for filename in filenames:
        read_result = env.execute({
            "command": "cat " + shlex.quote(filename)
        })

        source = read_result.get("output", "")
        if not source:
            continue

        analysis = analyze_source(source)

        if analysis.get("valid_python"):
            for function in analysis["functions"]:
                function["file"] = filename
            analyses.extend(analysis["functions"])

    combined = {
        "valid_python": True,
        "functions": analyses,
    }

    return build_test_plan(combined)


def solve(task, model, env) -> None:
    prompts = yaml.safe_load(
        (Path(task.student_dir) / "prompts" / "agent.yaml").read_text()
    )

    try:
        strategy_plan = _get_project_analysis(env, task.package)[:20]
    except Exception as error:
        strategy_plan = []
        print(f"Strategy analysis warning: {error}")

    strategy_instructions = (
        "\n\n## Strategy Coordination Plan\n"
        "Use this plan to prioritize testing. Only apply properties "
        "and expected behaviour supported by project documentation "
        "and docstrings.\n"
        + json.dumps(strategy_plan, indent=2)
    )

    agent = DefaultAgent(
        model,
        env,
        system_template=prompts["system_template"] + strategy_instructions,
        instance_template=prompts["instance_template"],
        step_limit=task.step_limit,
        cost_limit=0,
        output_path=task.trajectory_path,
    )

    agent.run(
        project=task.project,
        package=task.package,
        summary=task.summary,
        new_tests_dir=task.new_tests_dir,
        max_tests=task.max_tests,
        tools=task.tools,
    )
