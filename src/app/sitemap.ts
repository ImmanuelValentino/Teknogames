import { MetadataRoute } from "next";
import { getDiscoveredGames, CATEGORIES } from "@/lib/games";
import { getGamesByCategory } from "@/lib/games-data";
import { getGamePortalUrl } from "@/lib/site";

export const dynamic = "force-static";

export default function sitemap(): MetadataRoute.Sitemap {
  const games = getDiscoveredGames();
  const currentDate = new Date().toISOString();

  // Root / Homepage (Canonical with trailing slash for /games/)
  const routes: MetadataRoute.Sitemap = [
    {
      url: getGamePortalUrl(),
      lastModified: currentDate,
      changeFrequency: "daily",
      priority: 1.0,
    },
  ];

  // Category Pages (Skip any empty categories with zero games)
  CATEGORIES.filter(
    (c) => c.id !== "all" && getGamesByCategory(c.id).length > 0
  ).forEach((category) => {
    routes.push({
      url: getGamePortalUrl(`/category/${category.id}`),
      lastModified: currentDate,
      changeFrequency: "weekly",
      priority: 0.8,
    });
  });

  // Individual Discovered Game Pages
  games.forEach((game) => {
    routes.push({
      url: getGamePortalUrl(`/play/${game.slug}`),
      lastModified: currentDate,
      changeFrequency: "weekly",
      priority: 0.9,
    });
  });

  // AdSense Trust & Informational Pages
  (["/about", "/privacy-policy", "/terms", "/contact"] as const).forEach(
    (trustPath) => {
      routes.push({
        url: getGamePortalUrl(trustPath),
        lastModified: currentDate,
        changeFrequency: "monthly",
        priority: 0.5,
      });
    }
  );

  return routes;
}
