
"""Bounded execution of newly generated pytest candidate files."""

import shlex


def run_candidate_tests(
    env,
    output_dir,
    candidates,
    timeout_seconds=10,
    batch_size=10,
):
    """Run each newly created candidate once and summarize its result."""
    if not isinstance(candidates, list) or not candidates:
        return "No newly created candidate files required preflight execution."

    timeout_seconds = max(1, min(int(timeout_seconds), 10))
    batch_size = max(1, min(int(batch_size), 10))

    filenames = []
    seen = set()

    for candidate in candidates:
        if not isinstance(candidate, dict):
            continue

        filename = candidate.get("filename")

        if (
            not isinstance(filename, str)
            or not filename.startswith("test_agent_")
            or not filename.endswith(".py")
            or "/" in filename
            or "\\" in filename
            or filename in seen
        ):
            continue

        seen.add(filename)
        filenames.append(filename)

    if not filenames:
        return "No safe, newly created candidate filenames were available."

    results = []

    for offset in range(0, len(filenames), batch_size):
        batch = filenames[offset:offset + batch_size]
        commands = []

        for filename in batch:
            test_path = f"{str(output_dir).rstrip('/')}/{filename}"
            start_marker = f"__CANDIDATE_START__{filename}__"
            end_prefix = f"__CANDIDATE_END__{filename}__"

            commands.append(
                f"printf '%s\\n' {shlex.quote(start_marker)}; "
                f"timeout {timeout_seconds}s "
                "python -m pytest -q --tb=short --disable-warnings "
                f"{shlex.quote(test_path)}; "
                "status=$?; "
                f"printf '%s\\n' {shlex.quote(end_prefix)}\"$status\""
            )

        try:
            execution = env.execute({
                "command": "; ".join(commands)
            })
            output = execution.get("output", "")
        except Exception as error:
            output = ""
            for filename in batch:
                results.append({
                    "filename": filename,
                    "status": None,
                    "output": f"Execution infrastructure error: {error}",
                })
            continue

        for filename in batch:
            start_marker = f"__CANDIDATE_START__{filename}__"
            end_prefix = f"__CANDIDATE_END__{filename}__"

            start = output.find(start_marker)
            end = output.find(end_prefix, start + len(start_marker))

            if start == -1 or end == -1:
                results.append({
                    "filename": filename,
                    "status": None,
                    "output": "Could not retrieve a complete execution result.",
                })
                continue

            section = output[
                start + len(start_marker):end
            ].strip()

            end_line = output[end:].splitlines()[0]
            status_text = end_line[len(end_prefix):].strip()

            try:
                status = int(status_text)
            except ValueError:
                status = None

            results.append({
                "filename": filename,
                "status": status,
                "output": section,
            })

    passed = [item for item in results if item["status"] == 0]
    failed = [item for item in results if item["status"] == 1]
    timed_out = [item for item in results if item["status"] == 124]
    inconclusive = [
        item for item in results
        if item["status"] not in {0, 1, 124}
    ]

    lines = [
        "INITIAL CANDIDATE EXECUTION SUMMARY",
        f"Candidate files attempted: {len(results)}",
        f"Passed: {len(passed)}",
        f"Nonzero pytest results requiring review: {len(failed)}",
        f"Timed out: {len(timed_out)}",
        f"Inconclusive or infrastructure errors: {len(inconclusive)}",
        "",
        "A passing test has not demonstrated that it finds a bug.",
        "A failing test is not automatically evidence of a product bug.",
    ]

    for item in results:
        if item["status"] == 0:
            lines.append(f"PASS: {item['filename']}")
            continue

        if item["status"] == 1:
            classification = "FAILED — requires documentation review"
        elif item["status"] == 124:
            classification = "TIMEOUT — inconclusive"
        else:
            classification = "EXECUTION ERROR — inconclusive"

        lines.extend([
            "",
            f"{classification}: {item['filename']}",
            "Captured pytest output:",
            (item["output"] or "(no output)")[:3500],
        ])

    return "\n".join(lines)
