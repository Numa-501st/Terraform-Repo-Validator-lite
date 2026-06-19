# 🏗️ Terraform Repository Validator

A lightweight Python tool that scans Terraform repositories and validates common governance and security standards.

Built as a Python upskilling project with a focus on DevOps, Platform Engineering, and Infrastructure-as-Code (IaC) validation.

---

## ✨ Features

- 🔍 Recursively scans Terraform repositories
- 📦 Detects Terraform `.tf` files
- ☁️ Validates remote state backend configuration
- 🏷️ Checks for required resource tags
- 📛 Enforces naming convention standards
- 🔐 Detects potential hardcoded secrets
- 📄 Generates JSON validation reports
- 🚦 Exits gracefully when no Terraform files are found

---


## 📂 Project Structure

```text
terraform-validator/
│
├── reports/
│   └── validation_report.json
│
├── terraform-samples/
│   └── demo-repo/
│       ├── backend.tf
│       ├── main.tf
│       ├── variables.tf
│       └── secret.tf
│
├── src/
│   ├── terraform/
│   │   ├── file_scanner.py
│   │   └── validators.py
│   │
│   └── utils/
│       └── report_generator.py
│
├── validator.py
├── README.md
└── requirements.txt
```

---

## 🚀 Usage

Run the validator:

```bash
python3 validator.py
```

Example output:

```text
Found 4 Terraform files

Validation Results
----------------------------------

[PASS] Backend configuration found
[PASS] Required tags found
[PASS] All bucket names are valid
[WARNING] Potential hardcoded secrets detected

Report generated and saved to reports directory
```

---

## 📋 Example Report

```json
[
    {
        "check": "Backend Configuration",
        "status": "PASS"
    },
    {
        "check": "Required Tags",
        "status": "PASS"
    },
    {
        "check": "Naming Convention",
        "status": "PASS"
    },
    {
        "check": "Hardcoded Secrets",
        "status": "WARNING"
    }
]
```

---

## 🛠️ Technologies

- Python 3
- pathlib
- re (Regular Expressions)
- json

---

## 🚀 Future Improvements

Potential future enhancements for the project include:

* Parse Terraform using `python-hcl2` rather than regex-based validation
* Support validation of additional resource types beyond S3 buckets
* Implement configurable governance policies via YAML configuration files
* Add severity levels (INFO, WARNING, CRITICAL) to findings
* Generate Markdown and HTML reports alongside JSON output
* Add command-line arguments for repository selection and report locations
* Integrate with GitHub Actions for automated pull request validation
* Expand secret detection using common credential patterns and entropy checks
* Validate approved module sources and version constraints
* Add unit tests for validation logic

These improvements would move the project closer to an enterprise-grade Infrastructure-as-Code governance and compliance tool.


---



## ⚠️ Disclaimer

This project was built for learning and demonstration purposes and should not be considered a replacement for dedicated cloud security tooling.