"use client";

import { BarChart } from "echarts/charts";
import {
  GridComponent,
  TooltipComponent,
  type GridComponentOption,
  type TooltipComponentOption,
} from "echarts/components";
import * as echarts from "echarts/core";
import { SVGRenderer } from "echarts/renderers";
import { useEffect, useRef } from "react";

type ChartOption = echarts.ComposeOption<
  GridComponentOption | TooltipComponentOption
>;

echarts.use([BarChart, GridComponent, TooltipComponent, SVGRenderer]);

const values = [
  { day: "14/07", pass: 6, fail: 1 },
  { day: "15/07", pass: 7, fail: 2 },
  { day: "16/07", pass: 5, fail: 1 },
  { day: "17/07", pass: 8, fail: 0 },
  { day: "18/07", pass: 7, fail: 2 },
  { day: "19/07", pass: 6, fail: 3 },
];

export function SignalChart() {
  const container = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!container.current) return;
    const reducedMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)",
    ).matches;
    const chart = echarts.init(container.current, undefined, { renderer: "svg" });
    const option: ChartOption = {
      animation: !reducedMotion,
      grid: { left: 0, right: 0, top: 14, bottom: 24, containLabel: true },
      tooltip: { trigger: "axis" },
      xAxis: {
        type: "category",
        data: values.map((item) => item.day),
        axisLine: { lineStyle: { color: "#87938f" } },
        axisLabel: { color: "#667572", fontFamily: "IBM Plex Mono" },
      },
      yAxis: {
        type: "value",
        minInterval: 1,
        splitLine: { lineStyle: { color: "rgba(95,110,106,.18)" } },
        axisLabel: { color: "#667572", fontFamily: "IBM Plex Mono" },
      },
      series: [
        {
          name: "Đạt",
          type: "bar",
          stack: "runs",
          data: values.map((item) => item.pass),
          itemStyle: { color: "#0f766e" },
          barMaxWidth: 30,
        },
        {
          name: "Cần xử lý",
          type: "bar",
          stack: "runs",
          data: values.map((item) => item.fail),
          itemStyle: { color: "#f97316" },
          barMaxWidth: 30,
        },
      ],
    };
    chart.setOption(option);

    const observer = new ResizeObserver(() => chart.resize());
    observer.observe(container.current);
    return () => {
      observer.disconnect();
      chart.dispose();
    };
  }, []);

  return (
    <div className="chart-panel">
      <div className="chart-panel__heading">
        <div>
          <span className="eyebrow">RUN SIGNAL / 6 DAYS</span>
          <h2>Nhịp kiểm tra</h2>
        </div>
        <div className="chart-legend" aria-hidden="true">
          <span data-tone="pass">Đạt</span>
          <span data-tone="fail">Cần xử lý</span>
        </div>
      </div>
      <div
        aria-label="Biểu đồ cột số lần chạy đạt và cần xử lý trong sáu ngày"
        className="chart-canvas"
        ref={container}
        role="img"
      />
      <details className="chart-table">
        <summary>Xem dữ liệu biểu đồ</summary>
        <table>
          <thead>
            <tr>
              <th>Ngày</th>
              <th>Đạt</th>
              <th>Cần xử lý</th>
            </tr>
          </thead>
          <tbody>
            {values.map((item) => (
              <tr key={item.day}>
                <td>{item.day}</td>
                <td>{item.pass}</td>
                <td>{item.fail}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </details>
    </div>
  );
}
