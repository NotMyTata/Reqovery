
from pathlib import Path
from ollama import chat
import json
import re


# ============================================================
# CONFIGURATION
# ============================================================

IGNORED_DIRS = {
    ".git",
    ".vscode",
    "__pycache__",
    "node_modules",
    "vendor",
    "tests",
    "bootstrap",
    "config",
    "public",
    "storage",
    ".idea",
}

BATCH_SIZE = 40

MODEL_OPTIONS = {
    "temperature": 0,
    "num_ctx": 8192,
    "num_predict": 8192,
}


# ============================================================
# PROJECT FILE EXTRACTION
# ============================================================

def get_project_files(directory):
    root = Path(directory)

    if not root.is_dir():
        raise NotADirectoryError(
            f"Invalid directory: {directory}"
        )

    files = []

    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)

        # Ignore hidden files and excluded directories
        if any(
            part.startswith(".") or part in IGNORED_DIRS
            for part in relative.parts
        ):
            continue

        if path.is_file():
            files.append(relative.as_posix())

    return files


# ============================================================
# FILE BATCHING
# ============================================================

def chunk_files(files, batch_size=BATCH_SIZE):
    for i in range(0, len(files), batch_size):
        yield files[i:i + batch_size]


# ============================================================
# JSON PARSER
# ============================================================

def parse_ai_json(response_text):
    if not response_text or not response_text.strip():
        raise ValueError("AI returned empty content")

    response_text = response_text.strip()

    # Remove Markdown code fences
    response_text = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        response_text,
        flags=re.IGNORECASE
    ).strip()

    try:
        result = json.loads(response_text)

    except json.JSONDecodeError as e:
        print(f"\nJSON Error: {e}")
        print(
            response_text[
                max(0, e.pos - 150):
                e.pos + 150
            ]
        )

        raise ValueError(
            "AI returned invalid or incomplete JSON"
        ) from e

    if not isinstance(result, dict):
        raise ValueError("JSON root must be an object")

    return result


# ============================================================
# RESPONSE VALIDATION
# ============================================================

def validate_batch_result(result, batch):
    categories = ("relevant", "irrelevant")

    for category in categories:
        if not isinstance(result.get(category), list):
            raise ValueError(
                f"Missing or invalid category: {category}"
            )

    classified = []

    for category in categories:
        for item in result[category]:

            if not isinstance(item, dict):
                raise ValueError(
                    f"Invalid item in {category}"
                )

            if not isinstance(item.get("path"), str):
                raise ValueError(
                    f"Invalid path in {category}"
                )

            if not isinstance(item.get("rational"), str):
                raise ValueError(
                    f"Invalid rational in {category}"
                )

            classified.append(item["path"])

    expected = set(batch)
    actual = set(classified)

    if len(classified) != len(actual):
        raise ValueError(
            "Duplicate classifications detected"
        )

    missing = expected - actual
    unexpected = actual - expected

    if missing or unexpected:
        raise ValueError(
            f"Batch classification mismatch.\n"
            f"Missing: {sorted(missing)}\n"
            f"Unexpected: {sorted(unexpected)}"
        )

    return True


# ============================================================
# BATCH CLASSIFICATION
# ============================================================

def classify_batch(
    batch,
    batch_number,
    total_batches,
    model,
    prompt_template
):
    batch_structure = "\n".join(
        f"├── {path}" for path in batch
    )

    prompt = prompt_template.format(
        project_structure=batch_structure
    )

    print(
        f"\n[Batch {batch_number}/{total_batches}] "
        f"Classifying {len(batch)} files..."
    )

    response = chat(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a precise project file "
                    "classification engine. "
                    "Follow the requested JSON schema exactly. "
                    "Do not include explanations outside JSON. "
                    "Classify every supplied file exactly once."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json",
        options=MODEL_OPTIONS,
        think=False
    )

    # Ollama response extraction
    response_text = response.message.content

    print(
        f"  Prompt tokens: {response.prompt_eval_count}"
    )

    print(
        f"  Generated tokens: {response.eval_count}"
    )

    print(
        f"  Done reason: {response.done_reason}"
    )

    # Detect token exhaustion
    if response.done_reason == "length":
        print("  WARNING: Response may be truncated.")

    if not response_text:
        raise RuntimeError(
            f"Batch {batch_number} returned empty content.\n"
            f"Thinking: {response.message.thinking[:500]}"
        )

    # Parse and validate
    result = parse_ai_json(response_text)

    # validate_batch_result(result, batch)

    print(
        f"  Relevant: {len(result['relevant'])}"
    )

    print(
        f"  Irrelevant: {len(result['irrelevant'])}"
    )

    return result


# ============================================================
# MAIN SCOUT PIPELINE
# ============================================================



def scout_project(directory, model, output_file=None):

    root = Path(directory)

    BASE_DIR = Path(__file__).resolve().parent
    prompt_path = BASE_DIR / "prompts" / "scout.md"

    if not prompt_path.is_file():
        raise FileNotFoundError(prompt_path)

    prompt_template = prompt_path.read_text(encoding="utf-8")

    files = get_project_files(root)

    if not files:
        raise ValueError("No project files found")

    output_file = Path(
        output_file or root / "scout_result.json"
    )

    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Load previous results
    all_results = load_existing_results(output_file)

    # Identify already classified files
    classified = {
        item["path"]
        for category in ("relevant", "irrelevant")
        for item in all_results[category]
        if isinstance(item, dict) and "path" in item
    }

    # Only process remaining files
    remaining_files = [
        file for file in files
        if file not in classified
    ]

    total_batches = (
        len(files) + BATCH_SIZE - 1
    ) // BATCH_SIZE
    remaining_batches = (
        len(remaining_files) + BATCH_SIZE - 1
    ) // BATCH_SIZE

    print("\n========== SCOUT PROJECT ==========")
    print(f"Project: {root}")
    print(f"Model: {model}")
    print(f"Total files: {len(files)}")
    print(f"Already classified: {len(classified)}")
    print(f"Remaining files: {len(remaining_files)}")
    print(f"Batch size: {BATCH_SIZE}")
    print(f"Total batches: {total_batches}")
    print(f"Remaining batches: {remaining_batches}")
    print("===================================\n")

    # Process only unclassified files
    for index, batch in enumerate(
        chunk_files(files),
        start=total_batches-remaining_batches
    ):

        try:
            result = classify_batch(
                batch=batch,
                batch_number=index,
                total_batches=total_batches,
                model=model,
                prompt_template=prompt_template
            )

            all_results["relevant"].extend(
                result.get("relevant", [])
            )

            all_results["irrelevant"].extend(
                result.get("irrelevant", [])
            )

            # Save after every successful batch
            output_file.write_text(
                json.dumps(
                    all_results,
                    indent=4,
                    ensure_ascii=False
                ),
                encoding="utf-8"
            )

            print(
                f"Progress saved: "
                f"{len(classified) + sum(len(chunk) for chunk in list(chunk_files(remaining_files))[:index])}"
                f"/{len(files)}"
            )

        except Exception as e:
            print(f"\nBatch {index} failed: {e}")
            print("Progress from previous batches has been saved.")
            print("Run again to resume.")
            raise

    print("\n========== SCOUT COMPLETE ==========")
    print(f"Total files: {len(files)}")
    print(f"Relevant: {len(all_results['relevant'])}")
    print(f"Irrelevant: {len(all_results['irrelevant'])}")
    print(f"Output: {output_file}")
    print("====================================\n")

    return all_results



# ============================================================
# LOAD PREVIOUS RESULTS
# ============================================================


def load_existing_results(output_file):
    if not output_file.exists():
        return {
            "relevant": [],
            "irrelevant": []
        }

    try:
        with output_file.open("r", encoding="utf-8") as f:
            data = json.load(f)

        return {
            "relevant": data.get("relevant", []),
            "irrelevant": data.get("irrelevant", [])
        }

    except (json.JSONDecodeError, OSError):
        print("Warning: Existing result is invalid. Starting fresh.")
        return {
            "relevant": [],
            "irrelevant": []
        }