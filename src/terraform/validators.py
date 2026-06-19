import re 



def check_backend(terraform_files):

    backend_found = False

    for file in terraform_files:

        content = file.read_text()

        if re.search(
            r'backend\s+"[a-zA-Z0-9_]+"\s*{',
            content
        ):
            backend_found = True
            break

    if backend_found:

        return {
            "check": "Backend Configuration",
            "status": "PASS",
            "message": "Backend configuration found"
        }

    return {
        "check": "Backend Configuration",
        "status": "WARNING",
        "message": "No backend configuration detected"
    }

def check_required_tags(terraform_files):

    for file in terraform_files:

        content = file.read_text()

        if "resource" in content:

            if (
                "tags" in content and
                all(
                    tag in content
                    for tag in (
                        "Environment",
                        "Owner"
                    )
                )
            ):

                return {
                    "check": "Required Tags",
                    "status": "PASS",
                    "message": "Required tags found"
                }

    return {
        "check": "Required Tags",
        "status": "WARNING",
        "message": "Required tags missing"
    }


def check_naming_convention(terraform_files):

    pattern = r'bucket\s*=\s*"([^"]+)"'

    violations = []

    for file in terraform_files:

        content = file.read_text()

        buckets = re.findall(
            pattern,
            content
        )

        for bucket in buckets:

            if not re.match(
                r'^[a-z0-9-]+$',
                bucket
            ):

                violations.append(
                    {
                        "file": str(file),
                        "bucket": bucket
                    }
                )

    if violations:

        return {
            "check": "Naming Convention",
            "status": "WARNING",
            "message": "Naming convention violations detected",
            "violations": violations
        }

    return {
        "check": "Naming Convention",
        "status": "PASS",
        "message": "All bucket names are valid"
    }



def check_hardcoded_secrets(terraform_files):

    pattern = (
        r'variable\s+"[^"]*'
        r'(password|secret|token|key)'
        r'[^"]*"[\s\S]*?default\s*=\s*"[^"]+"'
    )

    violations = []

    for file in terraform_files:

        content = file.read_text()

        if re.search(
            pattern,
            content,
            re.IGNORECASE
        ):

            violations.append(
                str(file)
            )

    if violations:

        return {
            "check": "Hardcoded Secrets",
            "status": "WARNING",
            "message": "Potential hardcoded secrets detected",
            "files": violations
        }

    return {
        "check": "Hardcoded Secrets",
        "status": "PASS",
        "message": "No hardcoded secrets detected"
    }
