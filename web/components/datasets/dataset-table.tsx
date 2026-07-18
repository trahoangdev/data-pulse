"use client";

import {
  createColumnHelper,
  flexRender,
  getCoreRowModel,
  useReactTable,
} from "@tanstack/react-table";
import { ArrowUpRight, Search } from "lucide-react";
import Link from "next/link";
import { useMemo, useState } from "react";

import { StatusBadge } from "@/components/ui/status-badge";
import type { DatasetSummary } from "@/lib/api/types";
import { formatDateTime, formatNumber } from "@/lib/format";

const column = createColumnHelper<DatasetSummary>();

export function DatasetTable({ datasets }: { datasets: DatasetSummary[] }) {
  const [query, setQuery] = useState("");
  const filtered = useMemo(() => {
    const normalized = query.trim().toLocaleLowerCase("vi");
    if (!normalized) return datasets;
    return datasets.filter((dataset) =>
      `${dataset.name} ${dataset.dataset_id} ${dataset.tags.join(" ")}`
        .toLocaleLowerCase("vi")
        .includes(normalized),
    );
  }, [datasets, query]);

  const columns = useMemo(
    () => [
      column.accessor("name", {
        header: "Bộ dữ liệu",
        cell: ({ row, getValue }) => (
          <div>
            <Link
              className="dataset-link"
              href={`/dataset/?id=${encodeURIComponent(row.original.dataset_id)}`}
            >
              {getValue()}
              <ArrowUpRight aria-hidden="true" size={14} />
            </Link>
            <span className="dataset-id">{row.original.dataset_id}</span>
          </div>
        ),
      }),
      column.accessor("latest_run.result", {
        header: "Trạng thái",
        cell: ({ getValue }) => <StatusBadge result={getValue()} />,
      }),
      column.accessor("latest_run.row_count", {
        header: "Số dòng",
        cell: ({ getValue }) => (
          <span className="table-number">{formatNumber(getValue())}</span>
        ),
      }),
      column.accessor("latest_run.finding_counts.error", {
        header: "Lỗi",
        cell: ({ getValue }) => (
          <span className="table-number">{formatNumber(getValue())}</span>
        ),
      }),
      column.accessor("latest_run.completed_at", {
        header: "Cập nhật",
        cell: ({ getValue }) => (
          <span className="table-date">{formatDateTime(getValue())}</span>
        ),
      }),
    ],
    [],
  );

  // TanStack Table intentionally exposes a stateful headless API.
  // eslint-disable-next-line react-hooks/incompatible-library
  const table = useReactTable({
    data: filtered,
    columns,
    getCoreRowModel: getCoreRowModel(),
  });

  return (
    <section aria-labelledby="dataset-heading" className="data-section">
      <div className="section-heading">
        <div>
          <span className="eyebrow">REGISTRY / {filtered.length}</span>
          <h2 id="dataset-heading">Bộ dữ liệu mới nhất</h2>
        </div>
        <label className="search-control">
          <Search aria-hidden="true" size={16} />
          <span className="sr-only">Tìm bộ dữ liệu</span>
          <input
            onChange={(event) => setQuery(event.target.value)}
            placeholder="Tìm theo tên, ID, tag…"
            type="search"
            value={query}
          />
        </label>
      </div>

      <div className="table-scroll">
        <table>
          <thead>
            {table.getHeaderGroups().map((headerGroup) => (
              <tr key={headerGroup.id}>
                {headerGroup.headers.map((header) => (
                  <th key={header.id} scope="col">
                    {flexRender(
                      header.column.columnDef.header,
                      header.getContext(),
                    )}
                  </th>
                ))}
              </tr>
            ))}
          </thead>
          <tbody>
            {table.getRowModel().rows.map((row) => (
              <tr key={row.id}>
                {row.getVisibleCells().map((cell) => (
                  <td key={cell.id}>
                    {flexRender(cell.column.columnDef.cell, cell.getContext())}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      {filtered.length === 0 ? (
        <p className="empty-inline">Không có bộ dữ liệu phù hợp bộ lọc.</p>
      ) : null}
    </section>
  );
}
