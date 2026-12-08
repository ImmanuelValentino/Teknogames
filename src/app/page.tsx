import type { Metadata } from "next";
import HomeView from "@/components/game/HomeView";
import { INITIAL_GAMES } from "@/lib/games-data";
import { getGameAssetUrl, getGamePortalUrl } from "@/lib/site";

export const metadata: Metadata = {
  title: {
    absolute: "Teknogames - Game Online Gratis Tanpa Download",
  },
  description:
    "Mainkan 17+ game web HTML5 gratis tanpa download di Teknogames! Pilihan game arcade, olahraga, puzzle, strategi & multiplayer langsung di browser.",
  alternates: {
    canonical: getGamePortalUrl(""),
  },
  openGraph: {
    type: "website",
    locale: "id_ID",
    url: getGamePortalUrl(""),
    siteName: "Teknogames",
    title: "Teknogames - Game Online Gratis Tanpa Download",
    description:
      "Mainkan 17+ game web HTML5 gratis tanpa download di Teknogames! Pilihan game arcade, olahraga, puzzle, strategi & multiplayer langsung di browser.",
    images: [
      {
        url: getGameAssetUrl("/TeknoGame_logo_red.png"),
        alt: "Teknogames - Portal Game Web HTML5 Gratis Tanpa Download",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "Teknogames - Game Online Gratis Tanpa Download",
    description:
      "Mainkan 17+ game web HTML5 gratis tanpa download di Teknogames! Pilihan game arcade, olahraga, puzzle, strategi & multiplayer langsung di browser.",
    images: [getGameAssetUrl("/TeknoGame_logo_red.png")],
  },
};

export default function HomePage() {
  const jsonLdCollection = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    name: "Teknogames - Game Online Gratis Tanpa Download",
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
