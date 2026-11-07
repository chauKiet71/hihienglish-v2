import type { Metadata } from "next";
import StudyPage from "../study-page";

export const metadata: Metadata = { title: "Cá nhân · Hihi English", description: "Hồ sơ, học tiếp và cài đặt tài khoản Hihi English." };

export default function ProfileRoute() { return <StudyPage />; }
