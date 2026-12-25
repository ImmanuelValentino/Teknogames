import React from "react";
import { notFound } from "next/navigation";
import Link from "next/link";
import type { Metadata } from "next";
import {
  getCategoryLabel,
  getGameBySlug,
  INITIAL_GAMES,
} from "@/lib/games-data";
import {
  formatMetaDescription,
  getGamePortalUrl,
  getGameThumbnailUrl,
} from "@/lib/site";
import { getGameEditorial } from "@/lib/games-editorial";
import PlayPageView from "@/components/game/PlayPageView";

interface PlayPageProps {
  params: Promise<{ slug: string }>;
}

export function generateStaticParams() {
  return INITIAL_GAMES.map((game) => ({
    slug: game.slug,
  }));
}

export async function generateMetadata({
  params,
}: PlayPageProps): Promise<Metadata> {
  const { slug } = await params;
  const game = getGameBySlug(slug);

  if (!game) {
    return {
      title: "Permainan Tidak Ditemukan",
      robots: { index: false, follow: true },
    };
  }

  const seoTitle = `Main ${game.title} Gratis`;
  const withSuffix = `${game.description} Main gratis di browser Teknogames.`;
  const seoDesc =
    withSuffix.length <= 155
      ? withSuffix
      : formatMetaDescription(game.description, 155);
  const thumbUrl = getGameThumbnailUrl(game.slug, game.thumbnailUrl);

  return {
    title: seoTitle,
    description: seoDesc,
    alternates: {
      canonical: getGamePortalUrl(`/play/${game.slug}`),
    },
    robots: {
      index: true,
      follow: true,
      googleBot: {
        index: true,
        follow: true,
        "max-image-preview": "large",
      },
    },
    openGraph: {
      title: `${seoTitle} | Teknogames`,
      description: seoDesc,
      siteName: "Teknogames",
      url: getGamePortalUrl(`/play/${game.slug}`),
      type: "website",
      images: [
        {
          url: thumbUrl,
          width: 600,
          height: 400,
          alt: `Preview game ${game.title} di Teknogames`,
        },
      ],
    },
    twitter: {
      card: "summary_large_image",
      title: `${seoTitle} | Teknogames`,
      description: seoDesc,
      images: [thumbUrl],
    },
  };
}

export default async function PlayPage({ params }: PlayPageProps) {
  const { slug } = await params;
  const game = getGameBySlug(slug);

  if (!game) {
    notFound();
  }

  const relatedGames = INITIAL_GAMES.filter(
    (g) => g.id !== game.id && (g.category === game.category || g.featured)
  ).slice(0, 4);

  const thumbUrl = getGameThumbnailUrl(game.slug, game.thumbnailUrl);
  const editorial = getGameEditorial(game.slug, "id");

  const jsonLdGame = {
    "@context": "https://schema.org",
    "@type": "VideoGame",
    name: game.title,
    description: game.description,
    image: thumbUrl,
    genre: getCategoryLabel(game.category),
    applicationCategory: "Game",
    playMode: editorial?.playMode || "SinglePlayer",
    isAccessibleForFree: true,
    gamePlatform: ["Web Browser", "Mobile", "Desktop"],
    operatingSystem: "Peramban web modern yang mendukung HTML5",
    url: getGamePortalUrl(`/play/${game.slug}`),
    inLanguage: "id",
    offers: {
      "@type": "Offer",
      price: "0",
      priceCurrency: "IDR",
      availability: "https://schema.org/InStock",
    },
    author: {
      "@type": "Organization",
      name: "PT Teknotama Prakarsa Mulia",
      url: "https://teknotama.com",
    },
    publisher: {
      "@type": "Organization",
      name: "PT Teknotama Prakarsa Mulia",
      url: "https://teknotama.com",
    },
  };

  const jsonLdBreadcrumb = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      {
        "@type": "ListItem",
        position: 1,
        name: "Teknotama",
        item: "https://teknotama.com/",
      },
      {
        "@type": "ListItem",
        position: 2,
        name: "Tekno Game",
        item: getGamePortalUrl(),
      },
      {
        "@type": "ListItem",
        position: 3,
        name: getCategoryLabel(game.category),
        item: getGamePortalUrl(`/category/${game.category}`),
      },
      {
        "@type": "ListItem",
        position: 4,
        name: game.title,
        item: getGamePortalUrl(`/play/${game.slug}`),
      },
    ],
  };

  const jsonLdFaq =
    editorial?.faqs?.length
      ? {
          "@context": "https://schema.org",
          "@type": "FAQPage",
          mainEntity: editorial.faqs.map((item) => ({
            "@type": "Question",
            name: item.q,
            acceptedAnswer: {
              "@type": "Answer",
              text: item.a,
            },
          })),
        }
      : null;

  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLdGame) }}
      />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLdBreadcrumb) }}
      />
      {jsonLdFaq && (
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLdFaq) }}
        />
      )}

      <PlayPageView
        game={game}
        relatedGames={relatedGames}
        adSlot={process.env.NEXT_PUBLIC_ADSENSE_SLOT_PLAY || ""}
      />
    </>
  );
}
