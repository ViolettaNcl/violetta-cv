import type { Metadata } from "next";
import { Analytics } from "@vercel/analytics/next";
import "./globals.css";

export const viewport = { themeColor: "#07060d" };

export const metadata: Metadata = {
  title: "Violetta Nicolaou — Full-Stack .NET Developer",
  description: "Full-stack .NET developer with commercial experience in C#, ASP.NET Core, React and SQL Server. Open to fully remote roles and paid internships.",
  keywords: ["Junior Full-Stack Developer", ".NET Developer", "C#", "ASP.NET Core", "Entity Framework Core", "SQL Server", "TypeScript", "React", "Next.js", "JavaScript", "Docker", "Kotlin", "Android", "Junior .NET Developer", "freelance developer", "web app development", "Telegram bot", "landing page", "разработчик .NET", "разработка сайтов", "мобильное приложение", "προγραμματιστής"],
  authors: [{ name: "Violetta Nicolaou" }],
  metadataBase: new URL("https://violetta-cv.onrender.com"),
  openGraph: {
    title: "Violetta Nicolaou — Full-Stack Developer",
    description: "View commercial projects and download my CV. Open to fully remote roles and paid internships.",
    url: "https://violetta-cv.onrender.com",
    siteName: "Violetta Nicolaou",
    images: [{ url: "/img/og-image.jpg", width: 1200, height: 630, alt: "Violetta Nicolaou — Full-Stack Developer" }],
    type: "website",
  },
  twitter: { card: "summary_large_image", images: ["/img/og-image.jpg"] },
  icons: { icon: "/favicon.svg", apple: "/img/avatar.webp" },
  alternates: { canonical: "/" },
  robots: { index: true, follow: true },
};

const structuredData = {
  "@context": "https://schema.org",
  "@type": "Person",
  name: "Violetta Nicolaou",
  email: "mailto:violettanicolaou@gmail.com",
  url: "https://github.com/ViolettaNcl",
  sameAs: ["https://github.com/ViolettaNcl"],
  jobTitle: "Full-Stack .NET Developer",
  image: "https://violetta-cv.onrender.com/img/avatar.webp",
  description: "Freelance full-stack developer: web apps, mobile apps, APIs and bots.",
  knowsLanguage: ["Russian", "English", "Greek", "French"],
  knowsAbout: ["C#", ".NET", "ASP.NET Core", "Entity Framework Core", "SQL Server", "TypeScript", "React", "Next.js", "JavaScript", "Docker", "Kotlin", "Android", "Machine Learning"],
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>
        {children}
        {/* Vercel Web Analytics only exists on Vercel; elsewhere its script would 404. */}
        {process.env.VERCEL ? <Analytics /> : null}
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(structuredData) }} />
      </body>
    </html>
  );
}
