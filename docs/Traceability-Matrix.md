# Ma trận Truy vết Yêu cầu (Traceability Matrix) — Dự án FoodGo

Tài liệu này duy trì liên kết hai chiều (bidirectional traceability) giữa các tầng trong tháp yêu cầu: **NEED → FEAT → UC → SUPL / CR → Code (PR)**.

## 1. Sơ đồ phân rã yêu cầu (Requirement Hierarchy)

```mermaid
flowchart TD
    N1["#1 NEED-01: Đặt món nhanh & cá nhân hóa"]
    N2["#2 NEED-02: Tối ưu điều phối & GPS realtime"]
    N3["#3 NEED-03: Quản lý nhà hàng & đối soát minh bạch"]

    F1["#4 FEAT-01: Tìm kiếm & Đặt món trực tuyến"]
    F2["#5 FEAT-02: Thanh toán đa phương thức & Khuyến mãi"]
    F3["#6 FEAT-03: Điều phối tài xế & Theo dõi GPS"]
    F4["#7 FEAT-04: Cổng quản lý thực đơn & Doanh thu"]

    U1["#8 UC-OD-01: Tìm kiếm & lọc nhà hàng theo khoảng cách"]
    U2["#9 UC-OD-02: Thêm giỏ hàng, chọn topping & đặt đơn"]
    U3["#10 UC-PM-01: Áp mã giảm giá & thanh toán QR/Ví"]
    U4["#11 UC-DL-01: Tự động ghép tài xế gần nhất"]
    U5["#12 UC-DL-02: Theo dõi vị trí tài xế trên bản đồ GPS"]
    U6["#13 UC-MC-01: Nhà hàng cập nhật thực đơn & hết món"]

    S1["#14 SUPL-P-01: Hiệu năng <= 2s @ 10.000 CCU"]
    S2["#15 SUPL-R-01: Độ tin cậy GPS & đơn hàng >= 99.9%"]
    S3["#16 SUPL-S-01: Bảo mật thanh toán & TLS 1.3"]
    CR1["#17 CR-01: Đặt đơn nhóm (Group Order)"]

    N1 --> F1
    N1 --> F2
    N2 --> F3
    N3 --> F4

    F1 --> U1
    F1 --> U2
    F2 --> U3
    F3 --> U4
    F3 --> U5
    F4 --> U6

    S1 -.-> F1
    S1 -.-> F2
    S2 -.-> F3
    S3 -.-> F2
    CR1 -.-> U2
```

## 2. Bảng Ma trận Truy vết Chi tiết

| Issue | Mã YC | Loại | NEED | FEAT cha | UC / SUPL liên quan | Ưu tiên | Baseline (Milestone) | Trạng thái | Kiểm chứng / PR |
|---|---|---|---|---|---|---|---|---|---|
| [#1](https://github.com/nda2801/foodgo-requirements/issues/1) | `NEED-01` | NEED (Epic) | NEED-01 | — | `#4`, `#5` | P0-Critical | Phase 1 — MVP | In Progress | — |
| [#2](https://github.com/nda2801/foodgo-requirements/issues/2) | `NEED-02` | NEED (Epic) | NEED-02 | — | `#6` | P1-High | Phase 2 — Enhanced | Specified | — |
| [#3](https://github.com/nda2801/foodgo-requirements/issues/3) | `NEED-03` | NEED (Epic) | NEED-03 | — | `#7` | P2-Medium | Phase 3 — Advanced | In Analysis | — |
| [#4](https://github.com/nda2801/foodgo-requirements/issues/4) | `FEAT-01` | Feature | NEED-01 | — | `#8`, `#9`, `#14` | P0-Critical | Phase 1 — MVP | In Development | — |
| [#5](https://github.com/nda2801/foodgo-requirements/issues/5) | `FEAT-02` | Feature | NEED-01 | — | `#10`, `#14`, `#16` | P0-Critical | Phase 1 — MVP | Specified | — |
| [#6](https://github.com/nda2801/foodgo-requirements/issues/6) | `FEAT-03` | Feature | NEED-02 | — | `#11`, `#12`, `#15` | P1-High | Phase 2 — Enhanced | Specified | — |
| [#7](https://github.com/nda2801/foodgo-requirements/issues/7) | `FEAT-04` | Feature | NEED-03 | — | `#13` | P2-Medium | Phase 3 — Advanced | In Analysis | — |
| [#8](https://github.com/nda2801/foodgo-requirements/issues/8) | `UC-OD-01` | Use Case | NEED-01 | `FEAT-01` (#4) | `#14` | P0-Critical | Phase 1 — MVP | **Done** | PR [#18](https://github.com/nda2801/foodgo-requirements/pull/18) |
| [#9](https://github.com/nda2801/foodgo-requirements/issues/9) | `UC-OD-02` | Use Case | NEED-01 | `FEAT-01` (#4) | `#14`, `#17` | P0-Critical | Phase 1 — MVP | In Development | — |
| [#10](https://github.com/nda2801/foodgo-requirements/issues/10) | `UC-PM-01` | Use Case | NEED-01 | `FEAT-02` (#5) | `#14`, `#16` | P0-Critical | Phase 1 — MVP | Ready for Dev | — |
| [#11](https://github.com/nda2801/foodgo-requirements/issues/11) | `UC-DL-01` | Use Case | NEED-02 | `FEAT-03` (#6) | `#15` | P1-High | Phase 2 — Enhanced | Ready for Dev | — |
| [#12](https://github.com/nda2801/foodgo-requirements/issues/12) | `UC-DL-02` | Use Case | NEED-02 | `FEAT-03` (#6) | `#15` | P1-High | Phase 2 — Enhanced | Blocked (by `#11`) | — |
| [#13](https://github.com/nda2801/foodgo-requirements/issues/13) | `UC-MC-01` | Use Case | NEED-03 | `FEAT-04` (#7) | — | P2-Medium | Phase 3 — Advanced | In Analysis | — |
| [#14](https://github.com/nda2801/foodgo-requirements/issues/14) | `SUPL-P-01` | Non-functional | NEED-01 | `FEAT-01`, `FEAT-02` | `#8`, `#9`, `#10` (`FURPS-P`) | P0-Critical | Phase 1 — MVP | Ready for Dev | JMeter Plan |
| [#15](https://github.com/nda2801/foodgo-requirements/issues/15) | `SUPL-R-01` | Non-functional | NEED-02 | `FEAT-03` | `#11`, `#12` (`FURPS-R`) | P1-High | Phase 2 — Enhanced | Specified | Chaos/SLA Test |
| [#16](https://github.com/nda2801/foodgo-requirements/issues/16) | `SUPL-S-01` | Non-functional | NEED-01 | `FEAT-02` | `#10` (`FURPS-S`) | P0-Critical | Phase 1 — MVP | Ready for Dev | OWASP Audit |
| [#17](https://github.com/nda2801/foodgo-requirements/issues/17) | `CR-01` | Change Request | NEED-01 | `FEAT-01` (#4) | Tác động `#9` (`UC-OD-02`) | P2-Medium | Phase 2 — Enhanced | In Analysis (CCB) | — |
