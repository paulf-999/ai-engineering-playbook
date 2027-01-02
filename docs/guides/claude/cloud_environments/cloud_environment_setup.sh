#!/bin/bash
set -euo pipefail  # Fail fast, including on unset variables and errors anywhere in a pipeline.

# Description: Install the tools for a dbt, Snowflake, Airflow and Terraform repo in a Claude Code cloud environment
# Usage: paste into the environment's Setup script box, then change the versions below to match your project
#        (runs as root on Ubuntu 24.04, and needs the curl, python3 and uv that cloud sessions come with)

#=======================================================================
# Variables
#=======================================================================

# required: a failed install stops the script
TERRAFORM_VERSION="1.17.3"
DBT_CORE_VERSION="1.12.8"
DBT_SNOWFLAKE_VERSION="1.12.6"

# optional: a failed install only warns
SQLFLUFF_VERSION="4.6.1"
PRE_COMMIT_VERSION="4.7.0"
SHELLCHECK_PY_VERSION="0.12.0.1"  # the PyPI package that installs ShellCheck 0.12.0
AIRFLOW_VERSION=""  # blank skips Airflow, so set a version from 3.0.0 up, such as 3.4.1, to install it

# the Python every uv tool runs on, which must be one your Airflow version has a constraints file for
PYTHON_VERSION="3.12"

# where commands go, and where uv keeps each tool and any Python it downloads, outside root's home folder
BIN_DIR="${BIN_DIR:-/usr/local/bin}"
export UV_TOOL_BIN_DIR="${BIN_DIR}"
export UV_TOOL_DIR="${UV_TOOL_DIR:-/opt/uv/tools}"
export UV_PYTHON_INSTALL_DIR="${UV_PYTHON_INSTALL_DIR:-/opt/uv/python}"

#=======================================================================
# Functions
#=======================================================================

# Download Terraform, check it against HashiCorp's checksum, then install it
install_terraform() {
    local zip="terraform_${TERRAFORM_VERSION}_linux_amd64.zip"
    local url="https://releases.hashicorp.com/terraform/${TERRAFORM_VERSION}"
    curl -fsSL "${url}/${zip}" -o "${DOWNLOAD_DIR}/${zip}"
    curl -fsSL "${url}/terraform_${TERRAFORM_VERSION}_SHA256SUMS" -o "${DOWNLOAD_DIR}/SHA256SUMS"
    (cd "${DOWNLOAD_DIR}" && grep " ${zip}\$" SHA256SUMS | sha256sum --check -)
    python3 -m zipfile -e "${DOWNLOAD_DIR}/${zip}" "${DOWNLOAD_DIR}"
    install -m 0755 "${DOWNLOAD_DIR}/terraform" "${BIN_DIR}/terraform"
}

# Install a Python tool in its own virtual environment, replacing any other copy of its command
install_python_tool() { uv tool install --force --python "${PYTHON_VERSION}" "$@"; }

# Install an optional Python tool, or warn and carry on
install_optional() {
    install_python_tool "$@" || echo "WARNING: $1 didn't install, so this environment doesn't have it." >&2
}

# Install Airflow 3 with the versions its own constraints file pins, from the core package, which holds its command
install_airflow() {
    local url="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"
    install_optional "apache-airflow-core==${AIRFLOW_VERSION}" --with "apache-airflow==${AIRFLOW_VERSION}" --constraints "${url}"
}

#=======================================================================
# Main script logic
#=======================================================================
DOWNLOAD_DIR="$(mktemp -d)"
trap 'rm -r "${DOWNLOAD_DIR}"' EXIT

install_terraform
install_python_tool "dbt-core==${DBT_CORE_VERSION}" --with "dbt-snowflake==${DBT_SNOWFLAKE_VERSION}"

install_optional "sqlfluff==${SQLFLUFF_VERSION}"
install_optional "pre-commit==${PRE_COMMIT_VERSION}"
install_optional "shellcheck-py==${SHELLCHECK_PY_VERSION}"
if [[ -n "${AIRFLOW_VERSION}" ]]; then install_airflow; fi

# run the required tools, so one that installed but can't start also stops the script
"${BIN_DIR}/terraform" version
"${BIN_DIR}/dbt" --version
