import type { Metadata } from "next";
import TrustPageView from "@/components/layout/TrustPageView";
import { getGameAssetUrl, getGamePortalUrl } from "@/lib/site";

const PAGE_URL = getGamePortalUrl("/about");
const PAGE_TITLE = "Tentang Teknogames - Portal Game HTML5 Gratis";
const PAGE_DESC =
  "Kenali Teknogames, portal permainan web HTML5 gratis tanpa download persembahan PT Teknotama Prakarsa Mulia untuk desktop dan ponsel.";

export const metadata: Metadata = {
  title: PAGE_TITLE,
  description: PAGE_DESC,
  alternates: { canonical: PAGE_URL },
  robots: { index: true, follow: true },
  openGraph: {
    type: "website",
    locale: "id_ID",
    siteName: "Teknogames",
    url: PAGE_URL,
    title: `${PAGE_TITLE} | Teknogames`,
    description: PAGE_DESC,
    images: [{ url: getGameAssetUrl("/TeknoGame_logo_red.png"), alt: PAGE_TITLE }],
  },
  twitter: {
    card: "summary_large_image",
    title: `${PAGE_TITLE} | Teknogames`,
    description: PAGE_DESC,
    images: [getGameAssetUrl("/TeknoGame_logo_red.png")],
  },
};

export default function AboutPage() {
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "AboutPage",
    name: PAGE_TITLE,
    description: PAGE_DESC,
    url: PAGE_URL,
    inLanguage: "id-ID",
    publisher: {
      "@type": "Organization",
      name: "PT Teknotama Prakarsa Mulia",
      url: "https://teknotama.com/",
      email: "admin@teknotama.com",
    },
  };

  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
      />
      <TrustPageView pageKey="about" />
    </>
  );
}
