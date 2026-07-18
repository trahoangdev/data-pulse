import { Suspense } from "react";

import { DatasetDetailView } from "@/components/datasets/dataset-detail-view";

export const metadata = {
  title: "Chi tiết bộ dữ liệu",
};

export default function DatasetDetailPage() {
  return (
    <Suspense fallback={<div className="state-panel">Đang tải bộ dữ liệu…</div>}>
      <DatasetDetailView />
    </Suspense>
  );
}
