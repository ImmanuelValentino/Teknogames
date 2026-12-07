import type { Metadata } from "next";
import HomeView from "@/components/game/HomeView";
import { INITIAL_GAMES } from "@/lib/games-data";
import { getGamePortalUrl } from "@/lib/site";

export const metadata: Metadata = {
  title: {
    absolute: "Teknogames - Kumpulan Game Web HTML5 Gratis & Ringan",
  },
  description:
    "Mainkan 14+ game web HTML5 gratis tanpa download di Teknogames! Pilihan game arcade, puzzle, balap, strategi, dan sosial langsung dari browser.",
  alternates: {
    canonical: getGamePortalUrl(""),
  },
  openGraph: {
    type: "website",
    locale: "id_ID",
    url: getGamePortalUrl(""),
    siteName: "Teknogames",
    title: "Teknogames - Kumpulan Game Web HTML5 Gratis & Ringan",
    description:
      "Mainkan 14+ game web HTML5 gratis tanpa download di Teknogames! Pilihan game arcade, puzzle, balap, strategi, dan sosial langsung dari browser.",
    images: [
      {
        url: getGamePortalUrl("/TeknoGame_logo_red.png"),
        alt: "Teknogames - Kumpulan Game Web HTML5 Gratis & Ringan",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "Teknogames - Kumpulan Game Web HTML5 Gratis & Ringan",
    description:
      "Mainkan 14+ game web HTML5 gratis tanpa download di Teknogames! Pilihan game arcade, puzzle, balap, strategi, dan sosial langsung dari browser.",
    images: [getGamePortalUrl("/TeknoGame_logo_red.png")],
  },
};

export default function HomePage() {
  const jsonLdCollection = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    name: "Teknogames - Kumpulan Game Web HTML5 Gratis & Ringan",
    description:
      "Koleksi game web HTML5 gratis tanpa instalasi di portal resmi Teknogames.",
    url: getGamePortalUrl(""),
    inLanguage: "id-ID",
    mainEntity: {
      "@type": "ItemList",
      numberOfItems: INITIAL_GAMES.length,
      itemListElement: INITIAL_GAMES.map((game, index) => ({
        "@type": "ListItem",
        position: index + 1,
        name: game.title,
        url: getGamePortalUrl(`/play/${game.slug}`),
      })),
    },
  };

  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLdCollection) }}
      />
      <HomeView />
    </>
  );
}
