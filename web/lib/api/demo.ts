import type { DatasetList } from "@/lib/api/types";

export const demoDatasets: DatasetList = {
  total: 5,
  next_cursor: null,
  diagnostics: [],
  items: [
    {
      dataset_id: "vietnam-province-population",
      name: "Dân số theo tỉnh",
      description: "Theo dõi biến động dân số cấp tỉnh qua từng kỳ công bố.",
      owner: "Nhóm dữ liệu dân số",
      tags: ["dân-số", "tỉnh-thành"],
      latest_run: {
        run_id:
          "20260719T103000123456Z-550e8400e29b41d4a716446655440002",
        completed_at: "2026-07-19T10:30:01.123456Z",
        result: "FAILED",
        exit_code: 1,
        row_count: 63,
        finding_counts: { info: 1, warning: 1, error: 5, fatal: 0 },
      },
      baseline_run_id:
        "20260718T103000123456Z-550e8400e29b41d4a716446655440001",
    },
    {
      dataset_id: "public-school-directory",
      name: "Danh mục trường công",
      description: "Danh mục trường học công lập và mã đơn vị.",
      owner: "Nhóm giáo dục mở",
      tags: ["giáo-dục"],
      latest_run: {
        run_id:
          "20260719T091400330000Z-51ce8400e29b41d4a716446655440002",
        completed_at: "2026-07-19T09:14:00.330000Z",
        result: "PASSED",
        exit_code: 0,
        row_count: 12840,
        finding_counts: { info: 1, warning: 0, error: 0, fatal: 0 },
      },
      baseline_run_id:
        "20260719T091400330000Z-51ce8400e29b41d4a716446655440002",
    },
    {
      dataset_id: "district-budget-2026",
      name: "Ngân sách quận huyện 2026",
      description: "Theo dõi cấu trúc và tổng số dòng công bố ngân sách.",
      owner: "Phòng nghiên cứu ngân sách",
      tags: ["ngân-sách", "2026"],
      latest_run: {
        run_id:
          "20260719T083010010000Z-42ce8400e29b41d4a716446655440002",
        completed_at: "2026-07-19T08:30:10.010000Z",
        result: "FATAL",
        exit_code: 2,
        row_count: null,
        finding_counts: { info: 0, warning: 0, error: 0, fatal: 1 },
      },
      baseline_run_id: null,
    },
    {
      dataset_id: "air-quality-stations",
      name: "Trạm quan trắc không khí",
      description: "Danh mục trạm và trạng thái vận hành.",
      owner: "Mạng lưới môi trường",
      tags: ["môi-trường"],
      latest_run: {
        run_id:
          "20260718T222000000000Z-32ce8400e29b41d4a716446655440002",
        completed_at: "2026-07-18T22:20:00.000000Z",
        result: "PASSED",
        exit_code: 0,
        row_count: 238,
        finding_counts: { info: 2, warning: 1, error: 0, fatal: 0 },
      },
      baseline_run_id:
        "20260718T222000000000Z-32ce8400e29b41d4a716446655440002",
    },
    {
      dataset_id: "health-facilities",
      name: "Cơ sở y tế công",
      description: "Danh mục bệnh viện và cơ sở chăm sóc sức khỏe.",
      owner: "Nhóm dữ liệu y tế",
      tags: ["y-tế"],
      latest_run: {
        run_id:
          "20260718T181500000000Z-22ce8400e29b41d4a716446655440002",
        completed_at: "2026-07-18T18:15:00.000000Z",
        result: "INTERNAL_ERROR",
        exit_code: 3,
        row_count: null,
        finding_counts: { info: 0, warning: 0, error: 0, fatal: 1 },
      },
      baseline_run_id: null,
    },
  ],
};
