import { Database } from "lucide-react";

import { OverviewView } from "@/components/overview/overview-view";

export const metadata = {
  title: "Bộ dữ liệu",
};

export default function DatasetsPage() {
  return (
    <div className="page-stack">
      <div className="compact-title">
        <Database aria-hidden="true" />
        <div>
          <span className="eyebrow">DATASET REGISTRY</span>
          <h1>Bộ dữ liệu</h1>
        </div>
      </div>
      <OverviewView />
    </div>
  );
}
