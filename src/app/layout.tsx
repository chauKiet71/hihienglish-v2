import type { Metadata } from "next";
import "../styles.css";
import "../study.css";
import "../upgrade.css";
import "../profile.css";
import "../admin/admin.css";

export const metadata: Metadata = {
  title: "Hihi English · Học từng câu, tiến từng bước",
  description: "Hihi English — luyện viết tiếng Anh từng câu, từ A1 đến C2. Gõ, nghe, hiểu và tiến bộ mỗi ngày.",
  icons: { icon: "/hihi-logo.png", apple: "/hihi-logo.png" },
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="vi"><head>
    <meta name="theme-color" content="#f7f9f6" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
    <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;450;500;550;600;650;700;750;800&display=swap" rel="stylesheet" />
  </head><body>{children}</body></html>;
}
