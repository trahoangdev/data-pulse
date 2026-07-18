export function formatNumber(value: number | null): string {
  if (value === null) return "—";
  return new Intl.NumberFormat("vi-VN").format(value);
}

export function formatDateTime(value: string): string {
  return new Intl.DateTimeFormat("vi-VN", {
    dateStyle: "medium",
    timeStyle: "short",
  }).format(new Date(value));
}

export function shortId(value: string): string {
  if (value.length <= 18) return value;
  return `${value.slice(0, 13)}…${value.slice(-6)}`;
}
