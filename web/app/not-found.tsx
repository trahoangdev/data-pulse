import { RadioTower } from "lucide-react";
import Link from "next/link";

export default function NotFound() {
  return (
    <section className="state-panel">
      <RadioTower aria-hidden="true" />
      <h1>Không tìm thấy tín hiệu</h1>
      <p>Đường dẫn này không thuộc dashboard local hiện tại.</p>
      <Link className="back-link" href="/">
        Về tổng quan
      </Link>
    </section>
  );
}
