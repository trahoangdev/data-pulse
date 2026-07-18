"use client";

import { useQuery } from "@tanstack/react-query";
import {
  Activity,
  CircleDashed,
  Database,
  ShieldCheck,
  TriangleAlert,
} from "lucide-react";

import { SignalChart } from "@/components/charts/signal-chart";
import { DatasetTable } from "@/components/datasets/dataset-table";
import { Metric } from "@/components/ui/metric";
import { getDatasets } from "@/lib/api/client";

export function OverviewView() {
  const query = useQuery({
    queryKey: ["api-v1", "datasets"],
    queryFn: ({ signal }) => getDatasets(signal),
  });

  if (query.isPending) {
    return (
      <section aria-live="polite" className="state-panel">
        <CircleDashed aria-hidden="true" className="spin" />
        <p>Đang đọc tín hiệu từ DataPulse core…</p>
      </section>
    );
  }

  if (query.isError) {
    return (
      <section className="state-panel state-panel--error" role="alert">
        <TriangleAlert aria-hidden="true" />
        <h1>Không thể kết nối dashboard API</h1>
        <p>
          Khởi động bằng <code>datapulse serve</code> hoặc bật demo mode cho
          frontend development.
        </p>
      </section>
    );
  }

  const datasets = query.data.items;
  const passed = datasets.filter(
    (item) => item.latest_run.result === "PASSED",
  ).length;
  const attention = datasets.length - passed;
  const noBaseline = datasets.filter(
    (item) => item.baseline_run_id === null,
  ).length;

  return (
    <div className="page-stack">
      <section className="page-intro">
        <div>
          <span className="eyebrow">SYSTEM OVERVIEW / LIVE STATE</span>
          <h1>
            Tín hiệu dữ liệu,
            <br />
            <span>không phải phỏng đoán.</span>
          </h1>
        </div>
        <div className="page-intro__note">
          <Activity aria-hidden="true" />
          <p>
            Mọi chỉ số được đọc từ báo cáo <code>report-v1</code>. Dashboard
            không tự tính lại kết quả canonical.
          </p>
        </div>
      </section>

      <section aria-label="Chỉ số tổng quan" className="metrics-grid">
        <Metric
          icon={<Database size={22} />}
          label="DATASETS"
          note="Đang được giám sát"
          value={String(datasets.length).padStart(2, "0")}
        />
        <Metric
          icon={<ShieldCheck size={22} />}
          label="HEALTHY"
          note="Lần chạy gần nhất đạt"
          value={String(passed).padStart(2, "0")}
        />
        <Metric
          accent
          icon={<TriangleAlert size={22} />}
          label="ATTENTION"
          note="Cần điều tra ngay"
          value={String(attention).padStart(2, "0")}
        />
        <Metric
          icon={<CircleDashed size={22} />}
          label="NO BASELINE"
          note="Chưa có mốc so sánh"
          value={String(noBaseline).padStart(2, "0")}
        />
      </section>

      <div className="overview-grid">
        <SignalChart />
        <aside className="dispatch-panel">
          <span className="eyebrow">OPERATOR NOTE / 019</span>
          <h2>Ưu tiên schema drift trước row count.</h2>
          <p>
            Bộ dữ liệu dân số mất một cột bắt buộc trong lần chạy mới nhất.
            Baseline hiện tại vẫn được giữ nguyên.
          </p>
          <div className="dispatch-panel__meta">
            <span>SEVERITY / ERROR</span>
            <span>STAGE / COMPARISON</span>
          </div>
        </aside>
      </div>

      <DatasetTable datasets={datasets} />
    </div>
  );
}
