from terraform.file_scanner import find_terraform_files


terraform_files = find_terraform_files(
    "../terraform-samples/demo-repo"               # Point to dir to scan
)

print(
    f"Found {len(terraform_files)} Terraform files\n"
)

for file in terraform_files:
    print(file.name)