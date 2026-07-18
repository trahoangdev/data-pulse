const stages = [
  { label: "SOURCE", state: "complete" },
  { label: "PARSE", state: "complete" },
  { label: "PROFILE", state: "active" },
  { label: "VALIDATE", state: "warning" },
  { label: "REPORT", state: "idle" },
] as const;

export function SignalRail() {
  return (
    <aside aria-label="Trạng thái pipeline" className="signal-rail">
      <span className="signal-rail__title">PIPELINE / LIVE</span>
      <ol>
        {stages.map((stage, index) => (
          <li data-state={stage.state} key={stage.label}>
            <span aria-hidden="true" className="signal-rail__node" />
            <span className="signal-rail__index">
              {String(index + 1).padStart(2, "0")}
            </span>
            <span>{stage.label}</span>
          </li>
        ))}
      </ol>
    </aside>
  );
}
