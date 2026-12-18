#!/usr/bin/env python3
"""Python runner and input validator for hpe-food-self-declaration-nd15."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "352",
  "slug": "hpe-food-self-declaration-nd15",
  "title": "Thực hiện Tự công bố sản phẩm thực phẩm theo Nghị định 15/2018/NĐ-CP",
  "description": "Lập hồ sơ Tự công bố sản phẩm đối với thực phẩm thường đã qua chế biến bao gói sẵn, phụ gia thực phẩm, chất hỗ trợ chế biến và dụng cụ chứa đựng thực phẩm theo đúng quy trình hậu kiểm Nghị định 15/2018/NĐ-CP.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin chi tiết sản phẩm",
      "detail": "Tên sản phẩm, bảng thành phần cấu tạo (%), quy cách đóng gói, chất liệu bao bì tiếp xúc trực tiếp, thời hạn sử dụng."
    },
    {
      "field": "Mẫu sản phẩm để kiểm nghiệm",
      "detail": "Mẫu thành phẩm đại diện lô sản xuất hoặc nhập khẩu để gửi phòng thí nghiệm được chỉ định/công nhận ISO 17025."
    },
    {
      "field": "Giấy chứng nhận cơ sở đủ điều kiện ATTP",
      "detail": "Giấy chứng nhận ATTP hoặc chứng nhận tương đương (ISO 22000, HACCP, FSSC 22000, GMP) của nhà máy sản xuất."
    },
    {
      "field": "Mẫu nhãn sản phẩm dự kiến",
      "detail": "File thiết kế nhãn chính (và nhãn phụ tiếng Việt nếu là hàng nhập khẩu) thể hiện đầy đủ thông tin bắt buộc."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân loại nhóm sản phẩm và xác định thẩm quyền tiếp nhận",
      "actions": [
        "Xác minh sản phẩm thuộc nhóm Tự công bố (Điều 4 Nghị định 15/2018/NĐ-CP) và không chứa dược liệu/tác dụng hỗ trợ điều trị thuộc nhóm TPCN.",
        "Xác định cơ quan tiếp nhận tại địa phương (Ban Quản lý ATTP hoặc Chi cục ATVSTP / Sở Công Thương / Sở NN&PTNT tùy ngành hàng)."
      ]
    },
    {
      "stepTitle": "Xây dựng chỉ tiêu và thực hiện kiểm nghiệm an toàn thực phẩm",
      "actions": [
        "Lập danh mục chỉ tiêu kiểm nghiệm gồm: chỉ tiêu cảm quan, chỉ tiêu chất lượng chủ yếu, kim loại nặng, vi sinh vật và độc tố vi nấm theo QCVN tương ứng.",
        "Gửi mẫu đến phòng kiểm nghiệm đạt chuẩn ISO/IEC 17025 hoặc được Bộ Y tế chỉ định; lưu ý phiếu kết quả phải còn hiệu lực trong vòng 12 tháng."
      ]
    },
    {
      "stepTitle": "Soạn thảo Bản tự công bố và hoàn thiện nhãn sản phẩm",
      "actions": [
        "Điền Mẫu số 01 Phụ lục I ban hành kèm Nghị định 15/2018/NĐ-CP đảm bảo khớp 100% tên sản phẩm, thành phần, hạn sử dụng với nhãn và phiếu kiểm nghiệm.",
        "Rà soát nhãn hàng hóa theo Nghị định 111/2021/NĐ-CP và bảng thông tin dinh dưỡng theo Thông tư 29/2023/TT-BYT (nếu thuộc diện áp dụng)."
      ]
    },
    {
      "stepTitle": "Công khai thông tin và nộp hồ sơ cho cơ quan quản lý",
      "actions": [
        "Đăng tải Bản tự công bố trên trang thông tin điện tử của doanh nghiệp hoặc niêm yết công khai tại trụ sở chính.",
        "Nộp 01 bản qua đường bưu điện hoặc trực tiếp/trực tuyến đến cơ quan quản lý nhà nước có thẩm quyền để lưu trữ và đưa lên hệ thống dữ liệu."
      ]
    },
    {
      "stepTitle": "Kích hoạt lưu hành và chuẩn bị hồ sơ hậu kiểm",
      "actions": [
        "Ngay sau khi tự công bố, doanh nghiệp được quyền sản xuất, kinh doanh và chịu hoàn toàn trách nhiệm về an toàn của sản phẩm.",
        "Lưu giữ trọn bộ hồ sơ gốc (Bản tự công bố, Phiếu kiểm nghiệm, Nhãn, Giấy ATTP) tại trụ sở; cập nhật tự công bố mới nếu thay đổi tên, xuất xứ hoặc thành phần."
      ]
    }
  ],
  "rules": [
    "Hiệu lực Phiếu kết quả kiểm nghiệm dùng để tự công bố <= 12 tháng tính đến ngày nộp hồ sơ.",
    "Ngôn ngữ hồ sơ tự công bố phải bằng tiếng Việt; tài liệu nước ngoài phải được dịch thuật công chứng và còn hiệu lực tại thời điểm tự công bố.",
    "Quy tắc đổi mới hồ sơ: Thay đổi tên sản phẩm, xuất xứ, thành phần cấu tạo -> Bắt buộc Tự công bố lại; thay đổi khác -> Thông báo bằng văn bản."
  ],
  "pitfalls": [
    "Kiểm nghiệm thiếu chỉ tiêu an toàn bắt buộc theo QCVN hoặc sử dụng phòng Lab chưa được công nhận ISO/IEC 17025 trong phạm vi chỉ tiêu đó.",
    "Tên sản phẩm, quy cách bao gói hoặc địa chỉ nhà sản xuất trên Bản tự công bố không trùng khớp với Phiếu kiểm nghiệm và Nhãn thực tế.",
    "Đưa nhầm Thực phẩm bổ sung có công bố công dụng sức khỏe hoặc Thực phẩm bảo vệ sức khỏe vào diện Tự công bố thay vì Đăng ký bản công bố."
  ],
  "checklist": [
    "Bản tự công bố sản phẩm theo đúng Mẫu số 01 Phụ lục I Nghị định 15/2018/NĐ-CP.",
    "Phiếu kết quả kiểm nghiệm an toàn thực phẩm (còn hạn 12 tháng, chuẩn ISO/IEC 17025).",
    "Bản thiết kế nhãn chính/nhãn phụ đã kiểm tra tuân thủ quy định ghi nhãn và dinh dưỡng.",
    "Biên nhận nộp hồ sơ và bằng chứng đăng tải công khai trên website/trụ sở doanh nghiệp."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
