from pathlib import Path

from src.terraform.file_scanner import find_terraform_files
from src.terraform.validators import (
    check_backend,
    check_required_tags,
    check_naming_convention,
    check_hardcoded_secrets
)
from utils.report_generator import generate_json_report

terraform_files = find_terraform_files(
     "terraform-samples/demo-repo" )


print(
    f"Found {len(terraform_files)} Terraform files\n"
)
if not terraform_files:

    print(
        "[WARNING] No Terraform files found."
    )

    exit()

results = []

results.append(
    check_backend(terraform_files)
)

results.append(
    check_required_tags(terraform_files)
)

results.append(
    check_naming_convention(terraform_files)
)

results.append(
    check_hardcoded_secrets(terraform_files)
)

print("\nValidation Results")
print("----------------------------------")

for result in results:

    print(
        f"[{result['status']}] "
        f"{result['message']}"
    )

generate_json_report(results, "reports/validation_report.json")