import type { Metadata } from "next";
import StudyPage from "../../../study-page";

export const metadata: Metadata = {
  title: "Danh sách bài học · Hihi English",
  description: "Chọn bài học trong chủ đề và tiếp tục theo tiến độ của bạn.",
};

export default function TopicLessonsRoute() {
  return <StudyPage />;
}
