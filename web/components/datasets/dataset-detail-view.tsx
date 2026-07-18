"use client";

import { ArrowLeft, Clock3, Columns3, GitCompareArrows } from "lucide-react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";

import { Button } from "@/components/ui/button";
import { StatusBadge } from "@/components/ui/status-badge";
import { demoDatasets } from "@/lib/api/demo";
import { formatDateTime, formatNumber, shortId } from "@/lib/format";

export function DatasetDetailView() {
  const params = useSearchParams();
  const id = params.get("id") ?? demoDatasets.items[0]?.dataset_id ?? "";
  const dataset =
    demoDatasets.items.find((item) => item.dataset_id === id) ??
    demoDatasets.items[0];

  if (!dataset) return null;

  return (
    <div className="page-stack">
      <Link className="back-link" href="/datasets/">
        <ArrowLeft aria-hidden="true" size={16} />
        Trở lại bộ dữ liệu
      </Link>
      <section className="detail-hero">
        <div>
          <span className="eyebrow">DATASET / {dataset.dataset_id}</span>
          <h1>{dataset.name}</h1>
          <p>{dataset.description}</p>
        </div>
        <StatusBadge result={dataset.latest_run.result} />
      </section>
      <section className="technical-grid">
        <article>
          <Clock3 aria-hidden="true" />
          <span>Lần chạy gần nhất</span>
          <strong>{formatDateTime(dataset.latest_run.completed_at)}</strong>
        </article>
        <article>
          <Columns3 aria-hidden="true" />
          <span>Số dòng</span>
          <strong>{formatNumber(dataset.latest_run.row_count)}</strong>
        </article>
        <article>
          <GitCompareArrows aria-hidden="true" />
          <span>Baseline</span>
          <strong>
            {dataset.baseline_run_id
              ? shortId(dataset.baseline_run_id)
              : "CHƯA THIẾT LẬP"}
          </strong>
        </article>
      </section>
      <section className="inspection-panel">
        <div>
          <span className="eyebrow">LATEST RUN / INVESTIGATE</span>
          <h2>{shortId(dataset.latest_run.run_id)}</h2>
          <p>
            Mở lần chạy để xem findings, profile, schema diff và comparison với
            baseline hiện tại.
          </p>
        </div>
        <Link
          href={`/run/?id=${encodeURIComponent(dataset.latest_run.run_id)}`}
        >
          <Button>Điều tra lần chạy</Button>
        </Link>
      </section>
    </div>
  );
}
