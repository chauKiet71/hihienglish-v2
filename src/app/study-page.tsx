"use client";

import dynamic from "next/dynamic";

// The existing study view restores browser-only state during its first render.
const StudyApp = dynamic(() => import("../App"), { ssr: false });

export default function StudyPage() {
  return <StudyApp />;
}
