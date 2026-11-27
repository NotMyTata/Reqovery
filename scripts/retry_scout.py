
from pipelines.scout import scout_project, validate_results, load_existing_results, retry_invalid_results


def retry():
  dir="C:\\Users\\Sasmita\\Documents\\Kuliah\\TA\\lsp"
  model="qwen3.5:4b-q4_K_M"
  out_dir="C:\\Users\\Sasmita\\Documents\\Kuliah\\TA\\Reqovery\\output"
  out_file=out_dir+"\\scout_result.json"

  # scout_project(
  #     directory=dir,
  #     model=model,
  #     output_dir=out_dir
  # )

  existing = load_existing_results(out_file)
  validation = validate_results(dir, existing)

  if validation["valid"]:
      print("All files validated successfully.")
  else:
      print("Some files need attention.")

  # all_results, validation = retry_invalid_results(
  #         directory="C:\\Users\\Sasmita\\Documents\\Kuliah\\TA\\lsp",
  #         results=existing,
  #         model=model,
  #         output_file=out_file,
  #         max_retries=3
  #     )

retry()
