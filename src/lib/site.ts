export const SITE_URL = "https://teknotama.com";
export const TEKNOTAMA_REF_URL = "https://teknotama.com/?ref=teknogames";

export const GAME_BASE_PATH = (
  process.env.NEXT_PUBLIC_BASE_PATH ?? "/games"
).replace(/\/+$/, "");

export function getGamePortalUrl(path = ""): string {
  const cleanPath = path.trim();
  if (!cleanPath || cleanPath === "/") {
    return `${SITE_URL}${GAME_BASE_PATH}/`;
  }
  const normalized = cleanPath.startsWith("/") ? cleanPath : `/${cleanPath}`;
  return new URL(`${GAME_BASE_PATH}${normalized}`, SITE_URL)
    .toString()
    .replace(/\/$/, "");
}

export function getGamePortalPath(path = ""): string {
  const cleanPath = path.trim();
  if (!cleanPath || cleanPath === "/") {
    return `${GAME_BASE_PATH}/` || "/";
  }
  const suffix = `/${cleanPath.replace(/^\/+/, "")}`;
  return `${GAME_BASE_PATH}${suffix}` || "/";
}

export function getGameAssetUrl(assetPath: string): string {
  const clean = assetPath.trim();
  if (/^https?:\/\//i.test(clean)) return clean;
  const normalized = clean.startsWith("/") ? clean : `/${clean}`;
  if (GAME_BASE_PATH && normalized.startsWith(`${GAME_BASE_PATH}/`)) {
    // Avoid double /games/games when pointing to public/images/games/*
    if (normalized.startsWith(`${GAME_BASE_PATH}/images/`)) {
      return `${SITE_URL}${normalized}`;
    }
  }
  return `${SITE_URL}${GAME_BASE_PATH}${normalized}`;
}

export function getGameThumbnailUrl(slug: string, fallbackPath?: string): string {
  if (slug) {
    return getGameAssetUrl(`/images/games/${slug}.webp`);
  }
  return getGameAssetUrl(fallbackPath || "/TeknoGame_logo_red.png");
}

export function formatMetaDescription(text: string, maxLength = 155): string {
  const clean = text.replace(/\s+/g, " ").trim();
  if (clean.length <= maxLength) return clean;
  const slice = clean.slice(0, maxLength - 3);
  const lastSpace = slice.lastIndexOf(" ");
  const cut = lastSpace > 0 ? slice.slice(0, lastSpace) : slice;
  return `${cut.replace(/[\s,.;:!?-]+$/, "")}...`;
}
