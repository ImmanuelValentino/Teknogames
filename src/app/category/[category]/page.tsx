import React from "react";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { getGamesByCategory, CATEGORIES } from "@/lib/games-data";
import {
  formatMetaDescription,
  getGamePortalUrl,
  getGameThumbnailUrl,
} from "@/lib/site";
import CategoryView from "@/components/game/CategoryView";

interface CategoryPageProps {
  params: Promise<{ category: string }>;
}

export function generateStaticParams() {
  return CATEGORIES.filter((c) => c.id !== "all").map((c) => ({
    category: c.id,
  }));
}

export async function generateMetadata({
  params,
}: CategoryPageProps): Promise<Metadata> {
  const { category } = await params;
  const validCat = CATEGORIES.find((c) => c.id === category);

  if (!validCat) {
    return {
      title: "Kategori Tidak Ditemukan",
      robots: { index: false, follow: true },
    };
  }

  const games = getGamesByCategory(category);
  const isEmpty = games.length === 0;
  const isMabar = validCat.id === "game-mabar-online";
  const isNusantara = validCat.id === "game-nusantara";
  const title = isMabar
    ? "Game Mabar Online Gratis Tanpa Download"
    : isNusantara
      ? "Game Nusantara Online Gratis Tanpa Download"
      : `Game ${validCat.label} Online Gratis Tanpa Download`;
  const featuredList = games
    .slice(0, 3)
    .map((g) => g.title.split(":")[0])
    .join(", ");
  const rawDescription = isEmpty
    ? `Koleksi game ${validCat.label.toLowerCase()} HTML5 gratis di Teknogames sedang disiapkan.`
    : isMabar
      ? `Mainkan ${games.length} game mabar online gratis seperti ${featuredList} bareng teman langsung di browser tanpa download.`
      : isNusantara
        ? `Mainkan ${games.length} game bertema Indonesia seperti ${featuredList} dengan nuansa Jogja, Bali, hingga Banjarmasin gratis di browser.`
        : `Mainkan ${games.length} game ${validCat.label.toLowerCase()} online gratis seperti ${featuredList} langsung di browser tanpa download.`;
  const description = formatMetaDescription(rawDescription, 155);
  const canonicalUrl = getGamePortalUrl(`/category/${validCat.id}`);
  const previewImage = getGameThumbnailUrl(games[0]?.slug || "");

  return {
    title,
    description,
    alternates: {
      canonical: canonicalUrl,
    },
    robots: {
      index: !isEmpty,
      follow: true,
      googleBot: {
        index: !isEmpty,
        follow: true,
        "max-image-preview": "large",
      },
    },
    openGraph: {
      type: "website",
      locale: "id_ID",
      siteName: "Teknogames",
      url: canonicalUrl,
      title: `${title} | Teknogames`,
      description,
      images: [
        {
          url: previewImage,
          alt: `Kategori Game ${validCat.label} - Teknogames`,
        },
      ],
    },
    twitter: {
      card: "summary_large_image",
      title: `${title} | Teknogames`,
      description,
      images: [previewImage],
    },
  };
}

export default async function CategoryPage({ params }: CategoryPageProps) {
  const { category } = await params;
  const validCat = CATEGORIES.find((c) => c.id === category);

  if (!validCat) {
    notFound();
  }

  const games = getGamesByCategory(category);
  const canonicalUrl = getGamePortalUrl(`/category/${validCat.id}`);
  const isMabar = validCat.id === "game-mabar-online";
  const isNusantara = validCat.id === "game-nusantara";

  const jsonLdCollection = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    name: isMabar
      ? "Game Mabar Online Gratis - Teknogames"
      : isNusantara
        ? "Game Nusantara Online Gratis - Teknogames"
        : `Game ${validCat.label} Online Gratis - Teknogames`,
    description: isMabar
      ? "Kumpulan game mabar online HTML5 gratis tanpa instalasi di Teknogames."
      : isNusantara
        ? "Kumpulan game Nusantara bertema daerah, kuliner, dan budaya Indonesia gratis di Teknogames."
        : `Kumpulan game ${validCat.label.toLowerCase()} HTML5 gratis tanpa instalasi di Teknogames.`,
    url: canonicalUrl,
    inLanguage: "id-ID",
    mainEntity: {
      "@type": "ItemList",
      numberOfItems: games.length,
      itemListElement: games.map((game, index) => ({
        "@type": "ListItem",
        position: index + 1,
        name: game.title,
        url: getGamePortalUrl(`/play/${game.slug}`),
      })),
    },
  };

  const jsonLdBreadcrumb = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      {
        "@type": "ListItem",
        position: 1,
        name: "Teknogames",
        item: getGamePortalUrl(""),
      },
      {
        "@type": "ListItem",
        position: 2,
        name: validCat.label,
        item: canonicalUrl,
      },
    ],
  };

  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLdCollection) }}
      />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLdBreadcrumb) }}
      />
      <CategoryView
        categoryId={validCat.id}
        defaultLabel={validCat.label}
        games={games}
        adSlot={process.env.NEXT_PUBLIC_ADSENSE_SLOT_CATEGORY || ""}
      />
    </>
  );
}
