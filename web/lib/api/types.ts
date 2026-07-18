export type RunResult = "PASSED" | "FAILED" | "FATAL" | "INTERNAL_ERROR";

export interface FindingCounts {
  info: number;
  warning: number;
  error: number;
  fatal: number;
}

export interface LatestRun {
  run_id: string;
  completed_at: string;
  result: RunResult;
  exit_code: number;
  row_count: number | null;
  finding_counts: FindingCounts;
}

export interface DatasetSummary {
  dataset_id: string;
  name: string;
  description: string | null;
  owner: string | null;
  tags: string[];
  latest_run: LatestRun;
  baseline_run_id: string | null;
}

export interface Diagnostic {
  code: string;
  message: string;
}

export interface DatasetList {
  items: DatasetSummary[];
  next_cursor: string | null;
  total: number;
  diagnostics: Diagnostic[];
}

export interface Bootstrap {
  api_version: "1";
  csrf_token: string;
  default_locale: "vi";
  supported_locales: ["vi", "en"];
  capabilities: {
    baseline_accept: boolean;
    raw_report_download: boolean;
  };
}
