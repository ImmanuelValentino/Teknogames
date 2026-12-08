import type { Metadata } from "next";
import TrustPageView from "@/components/layout/TrustPageView";
import { getGameAssetUrl, getGamePortalUrl } from "@/lib/site";

const PAGE_URL = getGamePortalUrl("/privacy-policy");
const PAGE_TITLE = "Kebijakan Privasi & Cookie AdSense";
const PAGE_DESC =
  "Kebijakan Privasi resmi Teknogames mengenai penyimpanan lokal peramban tanpa login serta penggunaan cookie periklanan Google AdSense.";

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

export default function PrivacyPolicyPage() {
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "WebPage",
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
      <TrustPageView pageKey="privacy-policy" />
    </>
  );
}
