import { Suspense } from "react";

import { RunDetailView } from "@/components/runs/run-detail-view";

export const metadata = {
  title: "Chi tiết lần chạy",
};

export default function RunDetailPage() {
  return (
    <Suspense fallback={<div className="state-panel">Đang tải lần chạy…</div>}>
      <RunDetailView />
    </Suspense>
  );
}
