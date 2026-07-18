"use client";

import {
  ArrowLeft,
  Braces,
  CircleAlert,
  Copy,
  GitCompareArrows,
} from "lucide-react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";

import { Button } from "@/components/ui/button";
import { StatusBadge } from "@/components/ui/status-badge";
import { demoDatasets } from "@/lib/api/demo";
import { shortId } from "@/lib/format";

const findings = [
  {
    severity: "ERROR",
    code: "schema.missing_column",
    message: "Thiếu cột bắt buộc district_code.",
    stage: "VALIDATION",
  },
  {
    severity: "ERROR",
    code: "reference.unknown_value",
    message: "Mã đơn vị 999 không tồn tại trong reference đã chọn.",
    stage: "VALIDATION",
  },
  {
    severity: "WARNING",
    code: "comparison.row_count_decreased",
    message: "Số dòng giảm vượt ngưỡng cho phép.",
    stage: "COMPARISON",
  },
] as const;

export function RunDetailView() {
  const params = useSearchParams();
  const fallback = demoDatasets.items[0];
  const runId = params.get("id") ?? fallback?.latest_run.run_id ?? "unknown";
  const dataset =
    demoDatasets.items.find((item) => item.latest_run.run_id === runId) ??
    fallback;
  if (!dataset) return null;

  return (
    <div className="page-stack">
      <Link
        className="back-link"
        href={`/dataset/?id=${encodeURIComponent(dataset.dataset_id)}`}
      >
        <ArrowLeft aria-hidden="true" size={16} />
        Trở lại bộ dữ liệu
      </Link>
      <section className="detail-hero detail-hero--run">
        <div>
          <span className="eyebrow">RUN / {shortId(runId)}</span>
          <h1>Lần chạy cần điều tra</h1>
          <p>{dataset.name}</p>
        </div>
        <StatusBadge result={dataset.latest_run.result} />
      </section>

      <nav aria-label="Các vùng chi tiết lần chạy" className="tab-strip">
        <a aria-current="page" href="#findings">
          Findings <span>03</span>
        </a>
        <a href="#profile">Profile</a>
        <a href="#comparison">Comparison</a>
        <a href="#raw">JSON</a>
      </nav>

      <section aria-labelledby="findings-heading" id="findings">
        <div className="section-heading">
          <div>
            <span className="eyebrow">FINDING STREAM / ORDERED</span>
            <h2 id="findings-heading">Tín hiệu cần xử lý</h2>
          </div>
          <Button size="compact" variant="secondary">
            <Copy aria-hidden="true" size={14} />
            Sao chép run ID
          </Button>
        </div>
        <div className="finding-stack">
          {findings.map((finding, index) => (
            <article className="finding-row" key={finding.code}>
              <span className="finding-row__index">
                {String(index + 1).padStart(2, "0")}
              </span>
              <CircleAlert aria-hidden="true" size={19} />
              <div>
                <span className="finding-row__meta">
                  {finding.severity} / {finding.stage}
                </span>
                <h3>{finding.code}</h3>
                <p>{finding.message}</p>
              </div>
            </article>
          ))}
        </div>
      </section>

      <section className="comparison-scaffold" id="comparison">
        <GitCompareArrows aria-hidden="true" size={26} />
        <div>
          <span className="eyebrow">SCHEMA COMPARISON</span>
          <h2>Baseline → Current</h2>
        </div>
        <div className="diff-line">
          <span data-diff="removed">− district_code</span>
          <span data-diff="added">+ population_source</span>
        </div>
      </section>

      <section className="raw-scaffold" id="raw">
        <Braces aria-hidden="true" />
        <p>
          Canonical JSON viewer sẽ đọc trực tiếp từ{" "}
          <code>/api/v1/runs/{shortId(runId)}/report</code>.
        </p>
      </section>
    </div>
  );
}
