from pathlib import Path
from ollama import chat
import json
import re

IGNORED_DIRS = {
    ".git", ".vscode", "tests",
    "bootstrap", "config", "public",
    "resources", "routes", "storage"
}

def get_project_structure(directory):
    root = Path(directory)

    if not root.is_dir():
        raise NotADirectoryError(directory)

    lines = [f"{root.name}/"]

    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)

        if any(
            part.startswith(".") or part in IGNORED_DIRS
            for part in relative.parts
        ):
            continue

        depth = len(relative.parts) - 1
        prefix = "    " * depth
        name = path.name + ("/" if path.is_dir() else "")

        lines.append(f"{prefix}├── {name}")

    return "\n".join(lines)


def scout_project(directory, model, output_file=None):
    project_structure = get_project_structure(directory)

    BASE_DIR = Path(__file__).resolve().parent
    prompt_path = BASE_DIR / "prompts" / "scout.md"
    prompt = prompt_path.read_text(encoding="utf-8")
    prompt = prompt.format(project_structure=project_structure)

    response = chat(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        format="json",
        options={
            "temperature": 0,
            "num_ctx": 8192,
            "num_predict": 16384
        },
        think=False
    )

    response_text = response.message.content
    data = parse_ai_json(response_text)

    print(f"Done reason: {response.done_reason}")
    print(f"Prompt tokens: {response.prompt_eval_count}")
    print(f"Generated tokens: {response.eval_count}")
    print("Output characters:", len(response.message.content))

    # Check generation status
    if response.done_reason == "length":
        raise RuntimeError(
            "Model reached its generation token limit. "
            f"Generated {response.eval_count} tokens."
        )

    # Check empty response
    if not response_text:
        raise RuntimeError(
            "Model returned empty content.\n"
            f"Thinking: {response.message.thinking[:500]}"
        )

    # Parse JSON
    data = parse_ai_json(response_text)

    # Validate output
    for category in ("relevant", "irrelevant"):
        if not isinstance(data.get(category), list):
            raise ValueError(
                f"Invalid or missing category: {category}"
            )

        for item in data[category]:
            if not isinstance(item, dict):
                raise ValueError(f"Invalid item in {category}")

            if not isinstance(item.get("path"), str):
                raise ValueError(f"Invalid path in {category}")

            if not isinstance(item.get("rational"), str):
                raise ValueError(f"Invalid rational in {category}")

    # Save JSON
    output_file = Path(
        output_file or Path(directory) / "scout_result.json"
    )

    output_file.parent.mkdir(parents=True, exist_ok=True)

    output_file.write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    return data


def parse_ai_json(response_text):
    if not response_text:
        raise ValueError("AI response is empty")

    # Remove Markdown code fences if present
    response_text = response_text.strip()
    response_text = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        response_text
    )

    try:
        return json.loads(response_text)

    except json.JSONDecodeError as e:
        print(f"JSON Error: {e}")
        print(f"Line: {e.lineno}, Column: {e.colno}")
        print("Problematic text:")
        print(response_text[max(0, e.pos-150):e.pos+150])

        raise ValueError(
            "AI returned invalid or incomplete JSON. "
            "Check whether the response was truncated."
        )