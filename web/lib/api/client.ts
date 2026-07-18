import { demoDatasets } from "@/lib/api/demo";
import type { Bootstrap, DatasetList } from "@/lib/api/types";

class ApiError extends Error {
  constructor(
    message: string,
    readonly status: number,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

async function request<T>(path: string, signal?: AbortSignal): Promise<T> {
  const response = await fetch(`/api/v1${path}`, {
    headers: { Accept: "application/json" },
    cache: "no-store",
    signal,
  });
  if (!response.ok) {
    throw new ApiError(`Dashboard API returned ${response.status}.`, response.status);
  }
  return (await response.json()) as T;
}

export async function getBootstrap(signal?: AbortSignal): Promise<Bootstrap> {
  return request<Bootstrap>("/bootstrap", signal);
}

export async function getDatasets(signal?: AbortSignal): Promise<DatasetList> {
  if (process.env.NEXT_PUBLIC_DATAPULSE_DEMO === "1") {
    await new Promise((resolve) => setTimeout(resolve, 160));
    return demoDatasets;
  }
  return request<DatasetList>("/datasets?limit=100", signal);
}
