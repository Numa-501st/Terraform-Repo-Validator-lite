from pathlib import Path


def find_terraform_files(path):

    terraform_files = list(Path(path).rglob("*.tf"))

    return terraform_files