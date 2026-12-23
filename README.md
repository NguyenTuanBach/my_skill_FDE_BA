# Bộ skill cho BA, FDE và Tester

| Thư mục | Dành cho | Số skill |
|---|---|---|
| [0-Chung](0-Chung) | Mọi vai trò: phân loại yêu cầu, vẽ sơ đồ | 3 |
| [BA](BA) | Viết và rà soát yêu cầu | 10 |
| [FDE](FDE) | Làm việc với khách hàng, brief, tài liệu giải pháp, kiểm thử, prototype | 6 |
| [Tester](Tester) | Viết test case, lập kế hoạch UAT | 2 |
| [Khac](Khac) | Không thuộc ba vai trò trên hoặc chưa chạy được | 2 |

Mỗi skill là một thư mục. **Đọc `SKILL.md` trước**; `templates/` là mẫu, `references/` là tài liệu giải thích, `scripts/` là công cụ kiểm tra.

## Nên đọc theo thứ tự

1. [ba-gate](0-Chung/ba-gate/SKILL.md): hiểu cách chọn template và skill.
2. [uc-fpt](BA/uc-fpt/SKILL.md) và [hướng dẫn phân tích từng trường](BA/uc-fpt/references/field-analysis-guide.md): phần cốt lõi khi viết use case.
3. [uc-company](BA/uc-company/SKILL.md): so với mẫu FPT để thấy điểm khác nhau.
4. [srs-writer](BA/srs-writer/SKILL.md): cách ghép các phần thành một SRS.

## 0-Chung

| Skill | Dùng để |
|---|---|
| [ba-gate](0-Chung/ba-gate/SKILL.md) | Cổng vào: chọn template (FPT, công ty, khách hàng) và skill phù hợp; học template mới |
| [flowchart-bpmn](0-Chung/flowchart-bpmn/SKILL.md) | Vẽ flowchart, quy trình BPMN có swimlane |
| [diagramming](0-Chung/diagramming/SKILL.md) | Các sơ đồ còn lại: ERD, sequence, kiến trúc, deployment, mind map |

## BA

**Use case và user story**

| Skill | Dùng để | Template |
|---|---|---|
| [uc-fpt](BA/uc-fpt/SKILL.md) | Đặc tả use case | FPT |
| [uc-company](BA/uc-company/SKILL.md) | Đặc tả use case 13 trường | Công ty |
| [user-story-ac-writer](BA/user-story-ac-writer/SKILL.md) | User story và acceptance criteria | Chung |
| [usecase-diagram](BA/usecase-diagram/SKILL.md) | Sơ đồ use case | Chung |

**SRS**

| Skill | Dùng để | Template |
|---|---|---|
| [srs-writer](BA/srs-writer/SKILL.md) | Điểm vào của SRS: rà soát, sửa file Word, điều phối các phần | FPT |
| [srs-overall](BA/srs-overall/SKILL.md) | Mục 1: actor, luồng chính, danh sách UC, phân quyền | Theo FPT, cách làm dùng chung được |
| [srs-screen-spec](BA/srs-screen-spec/SKILL.md) | Mục 3: đặc tả màn hình | Theo FPT, cách làm dùng chung được |
| [srs-nfr](BA/srs-nfr/SKILL.md) | Mục 4: yêu cầu phi chức năng | Chung |
| [srs-br-msg](BA/srs-br-msg/SKILL.md) | Mục 5: business rule và thông báo hệ thống | Theo FPT, cách làm dùng chung được |
| [srs-docx-builder](BA/srs-docx-builder/SKILL.md) | Ghép các phần thành file Word, PDF | FPT |

Skill khai thác yêu cầu `ba` chỉ có ở `~/.claude/skills/ba`, gọi bằng `/ba`.

## FDE

Chưa rõ FDE là gì thì mở [tim-hieu-FDE.html](FDE/tim-hieu-FDE.html) trước, rồi đọc [năm giai đoạn của một dự án](FDE/fde-engagement/references/phases.md).

| Skill | Dùng để |
|---|---|
| [fde-customer-meeting](FDE/fde-customer-meeting/SKILL.md) | Chuẩn bị họp, câu hỏi phỏng vấn, biên bản, email xác nhận |
| [fde-engagement](FDE/fde-engagement/SKILL.md) | Brief một trang, tiêu chí thành công, đổi phạm vi, báo cáo tuần, báo cáo kết quả |
| [fde-solution-doc](FDE/fde-solution-doc/SKILL.md) | Mô tả giải pháp, đặc tả tích hợp, hướng dẫn vận hành, bàn giao, hướng dẫn một trang |
| [fde-testing](FDE/fde-testing/SKILL.md) | Kế hoạch kiểm thử, bộ ca có đáp án (cả cho AI), phân loại lỗi, báo cáo lỗi; script chấm GO / NO-GO |
| [prototype](FDE/prototype/SKILL.md) | Dựng nhiều phương án giao diện để khách chọn |
| [frontend-design](FDE/frontend-design/SKILL.md) | Hướng dẫn thiết kế giao diện có chủ đích |

`prototype` và `frontend-design` chưa cài vào Claude Code. FDE còn dùng được `ba`, `user-story-ac-writer`, `srs-nfr`, `test-case-writer`, `uat-plan` và cả nhóm 0-Chung.
Bốn skill `fde-*` là mẫu tự tổng hợp, không phải chuẩn của công ty nào. Nội dung tự viết; ý tưởng tham khảo từ [fdestack](https://github.com/Dan-Cleary/fdestack), [senior-fde](https://github.com/Harrypatria/senior-fde), [forward-deployed](https://github.com/anotb/forward-deployed) (đều MIT), [Umbrex](https://umbrex.com/resources/the-forward-deployed-engineer-playbook/) và [Perspective AI](https://getperspective.ai/blog/fde-discovery-playbook-validating-requirements-before-you-build-2026).

## Tester

| Skill | Dùng để |
|---|---|
| [test-case-writer](Tester/test-case-writer/SKILL.md) | Test case chức năng từ use case, user story, business rule; kiểm tra độ phủ; xuất Excel |
| [uat-plan](Tester/uat-plan/SKILL.md) | Kế hoạch UAT, kịch bản cho người dùng nghiệp vụ, mẫu ký nghiệm thu; BA cũng dùng |

Kế hoạch kiểm thử và báo cáo lỗi: dùng [fde-testing](FDE/fde-testing/SKILL.md).

## Khac

| Skill | Lý do để riêng |
|---|---|
| [grill-with-docs](Khac/grill-with-docs/SKILL.md) | Chưa chạy được: cần thêm `grilling` và `domain-modeling` |
| [higgsfield-youtube-thumbnail](Khac/higgsfield-youtube-thumbnail/SKILL.md) | Làm ảnh bìa YouTube, không liên quan BA, FDE, Tester |

## Lưu ý khi sắp xếp

- Thư mục này để đọc và chỉnh sửa. Claude Code chạy bản ở `~/.claude/skills`, nơi các skill phải nằm phẳng, không chia thư mục con. Sửa ở đây xong thì chép sang đó.
- Giữ nhóm `srs-*` và `uc-fpt` cạnh nhau: phần rà soát của `srs-writer` gọi script của các skill bên cạnh.
- Di chuyển `ba-gate` thì sửa đường dẫn `copies` trong `routes.json`, ở cả hai bản.
