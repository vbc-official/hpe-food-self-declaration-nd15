#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
