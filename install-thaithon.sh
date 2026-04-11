#!/usr/bin/env bash
set -euo pipefail

PREFIX="${HOME}/.local/bin"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="${PREFIX}/thaithon"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --prefix)
      PREFIX="$2"
      TARGET="${PREFIX}/thaithon"
      shift 2
      ;;
    *)
      echo "Unknown option: $1"
      echo "Usage: $0 [--prefix /path/to/bin]"
      exit 2
      ;;
  esac
done

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 not found. Install Python first (for macOS: brew install python@3.14)."
  exit 1
fi

mkdir -p "${PREFIX}"

cat > "${TARGET}" <<EOF
#!/usr/bin/env bash
exec python3 "${SCRIPT_DIR}/thaithon.py" "\$@"
EOF

chmod +x "${TARGET}"

echo "Installed command: ${TARGET}"
echo "Official Thai script extension: .thpy"
echo "Example: ${TARGET} รันไทย ${SCRIPT_DIR}/hello.thpy"

if [[ ":${PATH}:" != *":${PREFIX}:"* ]]; then
  echo
  echo "Add this to your shell profile (~/.zshrc):"
  echo "export PATH=\"${PREFIX}:\$PATH\""
fi
