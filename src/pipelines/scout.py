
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
# VALIDATE RESULTS
# ============================================================

def validate_results(directory, results):

    root = Path(directory)

    # Get all actual project files
    actual_files = set(get_project_files(directory))

    relevant = set(results.get("relevant", []))
    irrelevant = set(results.get("irrelevant", []))

    classified = relevant | irrelevant

    # Check missing and nonexistent files
    missing = actual_files - classified
    nonexistent = classified - actual_files

    # Check duplicate classifications
    duplicates = relevant & irrelevant

    print("\n========== VALIDATION ==========")
    print(f"Actual files: {len(actual_files)}")
    print(f"Classified files: {len(classified)}")
    print(f"Relevant: {len(relevant)}")
    print(f"Irrelevant: {len(irrelevant)}")
    print(f"Missing classifications: {len(missing)}")
    print(f"Nonexistent files: {len(nonexistent)}")
    print(f"Duplicate classifications: {len(duplicates)}")

    if missing:
        print("\n--- Missing classifications ---")
        for path in sorted(missing):
            print(path)

    if nonexistent:
        print("\n--- Nonexistent files ---")
        for path in sorted(nonexistent):
            print(path)

    if duplicates:
        print("\n--- Duplicate classifications ---")
        for path in sorted(duplicates):
            print(path)

    print("================================\n")

    return {
        "valid": not (missing or nonexistent or duplicates),
        "missing": sorted(missing),
        "nonexistent": sorted(nonexistent),
        "duplicates": sorted(duplicates)
    }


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

def scout_project(directory, model, output_dir=None):

    root = Path(directory)

    output_dir = Path(
        output_dir or root
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "scout_result.json"

    prompt_template = generate_prompt()

    files = get_project_files(root)

    if not files:
        raise ValueError("No project files found")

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

    output_file = Path(output_file).resolve()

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

# ============================================================
# RETRY INVALID RESULT
# ============================================================

def retry_invalid_results(
    directory,
    results,
    model,
    output_file,
    max_retries=3
):
    root = Path(directory).resolve()
    output_file = Path(output_file).resolve()
    prompt_template = generate_prompt()

    actual_files = set(get_project_files(root))

    # Work on copies to avoid modifying the original object
    results = {
        "relevant": list(results.get("relevant", [])),
        "irrelevant": list(results.get("irrelevant", []))
    }

    def save():
        output_file.parent.mkdir(parents=True, exist_ok=True)

        output_file.write_text(
            json.dumps(results, indent=4, ensure_ascii=False),
            encoding="utf-8"
        )

    for attempt in range(1, max_retries + 1):

        print(f"\n========== RETRY {attempt}/{max_retries} ==========")

        relevant = set(results["relevant"])
        irrelevant = set(results["irrelevant"])

        # 1. Resolve duplicates
        duplicates = relevant & irrelevant

        if duplicates:
            print(f"Removing {len(duplicates)} duplicates")

            # Keep duplicates in relevant
            results["irrelevant"] = [
                path for path in results["irrelevant"]
                if path not in duplicates
            ]

        # 2. Remove nonexistent files
        classified = (
            set(results["relevant"]) |
            set(results["irrelevant"])
        )

        nonexistent = classified - actual_files

        if nonexistent:
            print(f"Removing {len(nonexistent)} nonexistent files")

            results["relevant"] = [
                path for path in results["relevant"]
                if path not in nonexistent
            ]

            results["irrelevant"] = [
                path for path in results["irrelevant"]
                if path not in nonexistent
            ]

        # 3. Find missing files
        classified = (
            set(results["relevant"]) |
            set(results["irrelevant"])
        )

        missing = actual_files - classified

        print(f"Missing files: {len(missing)}")

        # Save cleanup immediately
        save()

        # 4. Everything is valid
        if not missing:
            print("\nAll files classified successfully!")
            break

        # 5. Reclassify only missing files
        print(f"Reclassifying {len(missing)} files...")

        try:
            batch_result = classify_batch(
                batch=sorted(missing),
                batch_number=attempt,
                total_batches=max_retries,
                model=model,
                prompt_template=prompt_template
            )

            results["relevant"].extend(
                batch_result.get("relevant", [])
            )

            results["irrelevant"].extend(
                batch_result.get("irrelevant", [])
            )

            save()

        except Exception as e:
            print(f"Retry failed: {e}")
            print("Previous progress has been saved.")
            break

    # 6. Final validation
    validation = validate_results(root, results)

    save()

    if validation["valid"]:
        print("\nSUCCESS: All files classified exactly once.")
    else:
        print("\nWARNING: Some files still need attention.")
        print(f"Remaining missing: {len(validation['missing'])}")

    return results, validation

# ============================================================
# GENERATE PROMPT
# ============================================================

def generate_prompt():
    BASE_DIR = Path(__file__).resolve().parent
    prompt_path = BASE_DIR / "prompts" / "scout.md"

    if not prompt_path.is_file():
        raise FileNotFoundError(prompt_path)

    prompt_template = prompt_path.read_text(encoding="utf-8")

    return prompt_template