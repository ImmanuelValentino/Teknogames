import type { Metadata, Viewport } from "next";
import "./globals.css";
import ClientLayout from "@/components/layout/ClientLayout";
import {
  GAME_BASE_PATH,
  SITE_URL,
  getGamePortalUrl,
} from "@/lib/site";
import { INITIAL_GAMES } from "@/lib/games-data";

const HOME_META_DESCRIPTION = `Mainkan ${INITIAL_GAMES.length}+ game online HTML5 gratis tanpa download di Teknogames. Tersedia game arkade, olahraga, puzzle, dan multiplayer di browser.`;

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
    default: "Teknogames - Game Online Gratis Tanpa Download",
    template: "%s | Teknogames",
  },
  description: HOME_META_DESCRIPTION,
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
  verification: {
    google: "Ah1PLcbGLxlQMDSBQG6VOTwoCrGjzWJOaTLr8d6L8g0",
  },
  icons: {
    icon: [{ url: `${GAME_BASE_PATH}/TeknoGame_logo_red.png`, type: "image/png" }],
    shortcut: `${GAME_BASE_PATH}/TeknoGame_logo_red.png`,
    apple: `${GAME_BASE_PATH}/TeknoGame_logo_red.png`,
  },
  openGraph: {
    type: "website",
    locale: "id_ID",
    url: getGamePortalUrl(""),
    siteName: "Teknogames",
    title: "Teknogames - Game Online Gratis Tanpa Download",
    description: HOME_META_DESCRIPTION,
    images: [
      {
        url: "https://teknotama.com/games/TeknoGame_logo_red.png",
        alt: "Teknogames - Portal Game Web HTML5 Gratis",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "Teknogames - Game Online Gratis Tanpa Download",
    description: HOME_META_DESCRIPTION,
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
              url: "https://teknotama.com/games/",
              description:
                "Portal game web HTML5 gratis tanpa download resmi PT Teknotama Prakarsa Mulia. Pilihan game arcade, olahraga, puzzle, petualangan, dan sosial ringan di browser.",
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
        <link rel="preconnect" href="https://www.googletagmanager.com" />
        <link rel="preconnect" href="https://teknotama.com" />
        <link rel="dns-prefetch" href="https://pagead2.googlesyndication.com" />
        <link rel="dns-prefetch" href="https://www.googletagmanager.com" />
        <link rel="dns-prefetch" href="https://teknotama.com" />

        {/* Normalisasi URL /games vs /games/ sebelum GA4 mencatat page_view */}
        <script
          dangerouslySetInnerHTML={{
            __html: `try {
              var p = window.location.pathname;
              if (p === "/games") {
                window.history.replaceState(null, "", "/games/" + window.location.search + window.location.hash);
              } else if (p.length > 7 && p.indexOf("/games/") === 0 && p.charAt(p.length - 1) === "/") {
                window.history.replaceState(null, "", p.replace(/\\/+$/, "") + window.location.search + window.location.hash);
              }
            } catch {}`,
          }}
        />

        {/* Google tag (gtag.js) - Tekno Game (G-BB3GKDLTSQ) */}
        <script
          async
          src="https://www.googletagmanager.com/gtag/js?id=G-BB3GKDLTSQ"
        />
        <script
          dangerouslySetInnerHTML={{
            __html: `window.dataLayer = window.dataLayer || [];
              function gtag(){dataLayer.push(arguments);}
              gtag('js', new Date());
              gtag('config', 'G-BB3GKDLTSQ');`,
          }}
        />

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
