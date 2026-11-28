import type { Metadata } from "next";
import StudyPage from "../study-page";

export const metadata: Metadata = { title: "Bảng xếp hạng · Hihi English", description: "Xem ai chăm học nhất tuần này trên Hihi English." };

export default function LeaderboardRoute() { return <StudyPage />; }
