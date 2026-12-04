import type { Metadata } from "next";
import { Suspense } from "react";
import localFont from "next/font/local";
import { Navbar } from "@/components/navbar";
import { Footer } from "@/components/footer";
import { PageviewTracker } from "@/components/pageview-tracker";
import { t } from "@/lib/i18n";
import { localeForRequest } from "@/lib/locale-server";
import "./globals.css";

const inter = localFont({
  src: "./fonts/Inter_24pt-Medium.ttf",
  weight: "500",
  variable: "--font-inter",
});

const notoSerifSc = localFont({
  src: [
    { path: "./fonts/NotoSerifSC-Regular.ttf", weight: "400" },
    { path: "./fonts/NotoSerifSC-Bold.ttf", weight: "700" },
  ],
  preload: false,
  variable: "--font-noto-serif-sc",
});

const baseMetadata: Metadata = {
  title: "墨鱼AI墨水屏 | InkSight",
  description: "墨鱼AI墨水屏（InkSight），一款支持在线刷机、模式配置与模式广场的 AI 电子墨水屏桌面伴侣。",
  keywords: ["InkSight", "墨鱼AI墨水屏", "墨鱼", "电子墨水屏", "E-Ink", "ESP32", "LLM", "桌面摆件"],
  manifest: "/manifest.json",
  other: {
    "apple-mobile-web-app-capable": "yes",
    "apple-mobile-web-app-status-bar-style": "black-translucent",
    "mobile-web-app-capable": "yes",
  },
};

export async function generateMetadata(): Promise<Metadata> {
  const locale = await localeForRequest();
  return {
    ...baseMetadata,
    title: t(locale, "meta.title"),
    description: t(locale, "meta.description"),
  };
}

export default async function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  const locale = await localeForRequest();
  const lang = locale === "en" ? "en-US" : "zh-CN";

  return (
    <html lang={lang}>
      <body className={`${inter.variable} ${notoSerifSc.variable} antialiased`}>
        <Suspense fallback={null}>
          <PageviewTracker />
        </Suspense>
        <Navbar />
        <main className="min-h-screen">{children}</main>
        <Footer />
      </body>
    </html>
  );
}
