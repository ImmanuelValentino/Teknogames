import type { Metadata, Viewport } from "next";
import "./globals.css";
import ClientLayout from "@/components/layout/ClientLayout";
import {
  GAME_BASE_PATH,
  SITE_URL,
} from "@/lib/site";

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  maximumScale: 5,
  themeColor: "#170b0d",
};

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  applicationName: "Teknogames",
  title: {
    default: "Teknogames - Kumpulan Game Web HTML5 Gratis & Ringan",
    template: "%s | Teknogames",
  },
  description:
    "Mainkan game web HTML5 gratis tanpa download di Teknogames! Nikmati game arcade, petualangan, puzzle, balap, aksi, dan sosial langsung di browser.",
  authors: [{ name: "PT Teknotama Prakarsa Mulia", url: "https://teknotama.com" }],
  creator: "PT Teknotama Prakarsa Mulia",
  publisher: "PT Teknotama Prakarsa Mulia",
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      "max-image-preview": "large",
      "max-video-preview": -1,
      "max-snippet": -1,
    },
  },
  icons: {
    icon: [{ url: `${GAME_BASE_PATH}/TeknoGame_logo_red.png`, type: "image/png" }],
    shortcut: `${GAME_BASE_PATH}/TeknoGame_logo_red.png`,
    apple: `${GAME_BASE_PATH}/TeknoGame_logo_red.png`,
  },
  openGraph: {
    type: "website",
    locale: "id_ID",
    url: "https://teknotama.com/games",
    siteName: "Teknogames",
    title: "Teknogames - Kumpulan Game Web HTML5 Gratis & Ringan",
    description:
      "Jelajahi game HTML5 gratis: arcade, petualangan, puzzle, balap, dan aksi. Main langsung dari browser tanpa instalasi.",
    images: [
      {
        url: "https://teknotama.com/games/TeknoGame_logo_red.png",
        alt: "Teknogames - Portal Game Web HTML5 Gratis",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "Teknogames - Kumpulan Game Web HTML5 Gratis & Ringan",
    description:
      "Mainkan game HTML5 gratis langsung di browser. Pilih arcade, puzzle, petualangan, balap, dan lainnya.",
    images: ["https://teknotama.com/games/TeknoGame_logo_red.png"],
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="id"
      suppressHydrationWarning
      className="antialiased dark"
    >
      <head>
        <script
          dangerouslySetInnerHTML={{
            __html: `try {
              document.documentElement.dataset.theme =
                localStorage.getItem("teknogame-theme") === "dark" ? "dark" : "light";
              var savedLang = localStorage.getItem("teknogame-lang");
              if (savedLang === "en" || savedLang === "id") {
                document.documentElement.dataset.lang = savedLang;
                document.documentElement.lang = savedLang;
              } else {
                document.documentElement.dataset.lang = "id";
                document.documentElement.lang = "id";
              }
              if (window.location.pathname === "/games/") {
                window.history.replaceState(
                  null,
                  "",
                  "/games" + window.location.search + window.location.hash
                );
              }
            } catch {
              document.documentElement.dataset.theme = "light";
              document.documentElement.dataset.lang = "id";
              document.documentElement.lang = "id";
            }`,
          }}
        />
        {/* Schema.org JSON-LD WebSite */}
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify({
              "@context": "https://schema.org",
              "@type": "WebSite",
              name: "Teknogames",
              alternateName: "Teknotama Games",
              url: "https://teknotama.com/games",
              description:
                "Mainkan game web HTML5 gratis tanpa download di Teknogames! Nikmati game arcade, petualangan, puzzle, balap, aksi, dan sosial langsung di browser.",
              inLanguage: "id-ID",
              publisher: {
                "@type": "Organization",
                name: "PT Teknotama Prakarsa Mulia",
                url: "https://teknotama.com",
              },
            }),
          }}
        />

        <link rel="preconnect" href="https://pagead2.googlesyndication.com" />
        <link rel="preconnect" href="https://teknotama.com" />
        <link rel="dns-prefetch" href="https://pagead2.googlesyndication.com" />
        <link rel="dns-prefetch" href="https://teknotama.com" />

        <meta name="google-adsense-account" content="ca-pub-2185327779136938" />
        <script
          async
          src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2185327779136938"
          crossOrigin="anonymous"
        />

      </head>
      <body className="min-h-full" suppressHydrationWarning>
        <ClientLayout>{children}</ClientLayout>
      </body>
    </html>
  );
}
