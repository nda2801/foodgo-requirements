# FoodGo — Hệ thống Quản lý Yêu cầu (Requirements Management)

> **Bài thực hành số 5 — Công cụ Quản lý Yêu cầu (ICTU)**  
> Kho lưu trữ trung tâm (Single Source of Truth) phục vụ quản lý vòng đời yêu cầu phần mềm theo chuẩn **CMMI-DEV (RDM)** & **BABOK v3.0** cho dự án **FoodGo (Ứng dụng Đặt và Giao Đồ ăn Trực tuyến)**.

---

## 1. Thông tin dự án
- **Dự án:** FoodGo — Nền tảng Đặt và Giao Đồ ăn Trực tuyến
- **Học phần:** Phân tích và Quản lý Yêu cầu
- **Quy mô nhóm:** 8 thành viên (2 BA, 4 Developer, 1 QA, 1 Product Owner)
- **Mô hình phát triển:** Agile / Scrum (2 tuần / sprint) kết hợp chốt Baseline theo Phase
- **Công cụ RM:** GitHub Issues, Milestones, Labels, Wiki & GitHub Actions (CI/CD + Traceability Automation)

---

## 2. Tổ chức 7 Hoạt động Quản lý Yêu cầu (RM) trên GitHub

| Hoạt động RM | Cách triển khai trong kho `foodgo-requirements` |
|---|---|
| **1. Versioning** | Lịch sử chỉnh sửa (edit history) của từng GitHub Issue & Git commit log cho tài liệu đặc tả. |
| **2. Baselining** | Quản lý qua **Milestones** tương ứng với 3 giai đoạn phát hành (`Phase 1 — MVP`, `Phase 2 — Enhanced`, `Phase 3 — Advanced`). |
| **3. Change Control** | Chuẩn hóa qua Issue Template **Change Request (`[CR]`)** + nhãn `change-request` kèm phân tích tác động (Impact Analysis) và quyết định CCB (ví dụ: [#17](https://github.com/nda2801/foodgo-requirements/issues/17)). |
| **4. Status Tracking** | Theo dõi qua bộ nhãn trạng thái (`needs-analysis`, `ready-for-dev`, `in-progress`, `blocked`) & bảng Kanban 6 cột (`Backlog → In Analysis → Specified → In Development → In Review → Done`). |
| **5. Traceability** | Liên kết hai chiều `NEED → FEAT → UC → SUPL → PR/Code` bằng **Task List (`- [ ] #id`)**, cross-reference, [Ma trận Truy vết](docs/Traceability-Matrix.md) và workflow tự động kiểm tra GAP. |
| **6. Prioritization** | Phân loại mức ưu tiên `P0-Critical` (Must-have, blocker) → `P3-Low` (Could-have) kết hợp mô hình Kano. |
| **7. Communication** | Thảo luận trực tiếp trên từng Issue, mention stakeholder, tóm tắt quyết định bằng AI và tự động phản hồi khi merge Pull Request. |

---

## 3. Cấu trúc Phân cấp Yêu cầu (Tháp Yêu cầu)

- **Tầng 1 — NEED (Nhu cầu kinh doanh):** Epic Issue gắn nhãn `NEED-01`, `NEED-02`, `NEED-03`, chứa Task List liên kết tới các `FEAT`.
- **Tầng 2 — FEAT (Tính năng sản phẩm):** Issue tạo từ mẫu `Feature Request (FEAT)` gắn nhãn `feature`, chứa Task List liên kết tới các `UC` con.
- **Tầng 3 — UC (Use Case / User Story):** Issue tạo từ mẫu `User Story (UC)` gắn nhãn `use-case`, đặc tả theo cấu trúc *Là một... tôi muốn... để...* và Acceptance Criteria chuẩn *Given-When-Then*.
- **Tầng 4 — SUPL (Yêu cầu phi chức năng):** Issue gắn nhãn `non-functional` + phân loại `FURPS-F/U/R/P/S` với chỉ số đo kiểm cụ thể.

### Vòng đời Trạng thái Yêu cầu (Kanban 6 cột)

| Cột Kanban | Nhãn / Trạng thái GitHub | Ý nghĩa |
|---|---|---|
| **1. Backlog** | Open (chưa gán sprint) | Yêu cầu mới ghi nhận, chờ đưa vào kế hoạch phân tích |
| **2. In Analysis** | `needs-analysis` | BA đang phỏng vấn stakeholder, phân tích & viết Acceptance Criteria |
| **3. Specified** | `ready-for-dev` | Đã chốt đặc tả & AC đầy đủ, sẵn sàng để Developer lập trình |
| **4. In Development** | `in-progress` / `blocked` | Developer đang hiện thực hóa trên nhánh tính năng ( hoặc đang bị chặn) |
| **5. In Review** | Open PR linked | Đã mở Pull Request, QA và Reviewer đang kiểm thử theo AC |
| **6. Done** | Closed (PR Merged) | Đã merge code, vượt qua kiểm thử và tự động đóng Issue |

---

## 4. Tự động hóa CI/CD & AI hỗ trợ RM

1. **Kiểm tra GAP Traceability tự động ([`check-traceability.yml`](.github/workflows/check-traceability.yml)):** Chạy định kỳ sáng thứ Hai hàng tuần (hoặc kích hoạt thủ công) bằng GitHub CLI để quét toàn bộ `use-case` và cảnh báo nếu có UC nào thiếu liên kết `FEAT ID`.
2. **Tự động đóng & cập nhật Issue khi Merge PR ([`auto-close-issue.yml`](.github/workflows/auto-close-issue.yml)):** Khi Pull Request chứa từ khóa `Closes #<id>` được merge vào `main`, GitHub Actions tự động ghi nhận commit SHA vào Issue và chuyển trạng thái hoàn thành (xem demo tại PR [#18](https://github.com/nda2801/foodgo-requirements/pull/18) → Issue [#8](https://github.com/nda2801/foodgo-requirements/issues/8)).
3. **Ứng dụng AI (Prompt Engineering cho RM):** Sinh Acceptance Criteria chuẩn *Given-When-Then* và tự động tóm tắt luồng thảo luận dài của stakeholder thành quyết định cốt lõi (xem bình luận thực tế tại Issue [#9](https://github.com/nda2801/foodgo-requirements/issues/9)).

---

## 5. Liên kết nhanh (Quick Links)

- 📊 **[Bảng Kanban 6 cột — FoodGo Requirement Tracker (Public Project)](https://github.com/users/nda2801/projects/4)**
- 📋 **[Danh sách toàn bộ Yêu cầu (Issues)](https://github.com/nda2801/foodgo-requirements/issues)**
- ➕ **[Tạo Yêu cầu mới từ Chuẩn Mẫu (4 Issue Templates)](https://github.com/nda2801/foodgo-requirements/issues/new/choose)**
- 🏷️ **[Hệ thống 22 Nhãn phân loại (Labels)](https://github.com/nda2801/foodgo-requirements/labels)**
- 🎯 **[Các mốc Baseline (Milestones Phase 1–3)](https://github.com/nda2801/foodgo-requirements/milestones)**
- 🔗 **[Ma trận Truy vết Yêu cầu (Traceability Matrix)](docs/Traceability-Matrix.md)**
- ⚙️ **[GitHub Actions — Tự động hóa RM](https://github.com/nda2801/foodgo-requirements/actions)**
