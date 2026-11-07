import type { Metadata } from "next";
import StudyPage from "../study-page";

export const metadata: Metadata = {
  title: "Nâng cấp Pro · Hihi English",
  description: "Xem các gói Pro và thời hạn sử dụng tại Hihi English.",
};

export default function UpgradeRoute() {
  return <StudyPage />;
}
