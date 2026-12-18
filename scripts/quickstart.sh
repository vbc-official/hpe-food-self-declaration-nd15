#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="352"
SKILL_SLUG="hpe-food-self-declaration-nd15"
REPO_URL="https://github.com/vbc-official/hpe-food-self-declaration-nd15.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin chi tiết sản phẩm" "Tên sản phẩm, bảng thành phần cấu tạo (%), quy cách đóng gói, chất liệu bao bì tiếp xúc trực tiếp, thời hạn sử dụng."
  printf '  - %s: %s\n' "Mẫu sản phẩm để kiểm nghiệm" "Mẫu thành phẩm đại diện lô sản xuất hoặc nhập khẩu để gửi phòng thí nghiệm được chỉ định/công nhận ISO 17025."
  printf '  - %s: %s\n' "Giấy chứng nhận cơ sở đủ điều kiện ATTP" "Giấy chứng nhận ATTP hoặc chứng nhận tương đương (ISO 22000, HACCP, FSSC 22000, GMP) của nhà máy sản xuất."
  printf '  - %s: %s\n' "Mẫu nhãn sản phẩm dự kiến" "File thiết kế nhãn chính (và nhãn phụ tiếng Việt nếu là hàng nhập khẩu) thể hiện đầy đủ thông tin bắt buộc."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản tự công bố sản phẩm theo đúng Mẫu số 01 Phụ lục I Nghị định 15/2018/NĐ-CP."
  printf '%s\n' "2. [ ] Phiếu kết quả kiểm nghiệm an toàn thực phẩm (còn hạn 12 tháng, chuẩn ISO/IEC 17025)."
  printf '%s\n' "3. [ ] Bản thiết kế nhãn chính/nhãn phụ đã kiểm tra tuân thủ quy định ghi nhãn và dinh dưỡng."
  printf '%s\n' "4. [ ] Biên nhận nộp hồ sơ và bằng chứng đăng tải công khai trên website/trụ sở doanh nghiệp."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
