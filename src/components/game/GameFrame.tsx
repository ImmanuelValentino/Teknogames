"use client";

import React, { useState, useEffect, useRef, useCallback } from "react";
import { Game } from "@/types/game";
import {
  Maximize2,
  Minimize2,
  RotateCcw,
  RotateCw,
  Smartphone,
  Heart,
  Share2,
  Trophy,
  Check,
  X,
} from "lucide-react";
import CategoryIcon from "./CategoryIcon";
import { useTranslation, getLocalizedCategoryLabel } from "@/lib/i18n";
import {
  toggleLocalFavorite,
  getLocalFavorites,
  addRecentGame,
  saveLocalScore,
} from "@/lib/local-storage";

interface GameFrameProps {
  game: Game;
  onOpenLeaderboard?: () => void;
}

type GtagWindow = Window & {
  gtag?: (...args: unknown[]) => void;
};

function trackGameEvent(
  eventName: "game_start" | "game_complete",
  params: Record<string, string | number>
) {
  if (typeof window === "undefined") return;
  const gtag = (window as GtagWindow).gtag;
  if (typeof gtag === "function") {
    gtag("event", eventName, params);
  }
}

type FullscreenElementWithWebkit = HTMLDivElement & {
  webkitRequestFullscreen?: () => Promise<void> | void;
};

type DocumentWithWebkitFullscreen = Document & {
  webkitFullscreenElement?: Element | null;
  webkitExitFullscreen?: () => Promise<void> | void;
};

type ScreenOrientationWithLock = ScreenOrientation & {
  lock?: (orientation: "landscape" | "portrait" | "any") => Promise<void>;
  unlock?: () => void;
};

function getNativeFullscreenElement(): Element | null {
  if (typeof document === "undefined") return null;
  const doc = document as DocumentWithWebkitFullscreen;
  return doc.fullscreenElement ?? doc.webkitFullscreenElement ?? null;
}

export default function GameFrame({ game, onOpenLeaderboard }: GameFrameProps) {
  const { lang, t } = useTranslation();
  const containerRef = useRef<HTMLDivElement>(null);
  const iframeRef = useRef<HTMLIFrameElement>(null);
  const hasTrackedStartRef = useRef(false);
  const nativeFullscreenEnteredRef = useRef(false);
  const prevBodyOverflowRef = useRef<string>("");

  const [isFullscreen, setIsFullscreen] = useState(false);
  const [preferLandscapeSession, setPreferLandscapeSession] = useState(false);
  const [isPortrait, setIsPortrait] = useState(false);
  const [rotateHintDismissed, setRotateHintDismissed] = useState(false);
  const [isFavorite, setIsFavorite] = useState(false);
  const [showToast, setShowToast] = useState(false);
  const [toastMessage, setToastMessage] = useState("");
  const [lastScore, setLastScore] = useState<number | null>(null);

  useEffect(() => {
    const favs = getLocalFavorites();
    setIsFavorite(favs.includes(game.id));
    addRecentGame(game.id);
    hasTrackedStartRef.current = false;
  }, [game.id]);

  useEffect(() => {
    const handleMessage = (e: MessageEvent) => {
      if (e.origin && e.origin !== window.location.origin) return;
      if (!e.data || typeof e.data !== "object") return;

      const msgType = e.data.type;
      if (
        msgType === "GAME_OVER" ||
        msgType === "teknogames_game_over" ||
        msgType === "GAME_COMPLETE" ||
        msgType === "GAME_SCORE"
      ) {
        const score = Number(e.data.score) || 0;
        if (msgType === "GAME_OVER") {
          setLastScore(score);
          saveLocalScore(game.id, score);
        } else if (score > 0) {
          saveLocalScore(game.id, score);
        }
        trackGameEvent("game_complete", {
          game_slug: game.slug,
          game_category: game.category,
          game_title: game.title,
          score,
        });
      }
    };

    window.addEventListener("message", handleMessage);
    return () => window.removeEventListener("message", handleMessage);
  }, [game.id, game.slug, game.category, game.title]);

  useEffect(() => {
    if (lastScore !== null) {
      const timer = setTimeout(() => {
        setLastScore(null);
      }, 3500);
      return () => clearTimeout(timer);
    }
  }, [lastScore]);

  useEffect(() => {
    const updateOrientation = () => {
      const portrait = window.innerHeight > window.innerWidth;
      setIsPortrait(portrait);
      if (!portrait) {
        setRotateHintDismissed(false);
      }
    };
    updateOrientation();
    window.addEventListener("resize", updateOrientation);
    window.addEventListener("orientationchange", updateOrientation);
    return () => {
      window.removeEventListener("resize", updateOrientation);
      window.removeEventListener("orientationchange", updateOrientation);
    };
  }, []);

  const unlockOrientation = useCallback(() => {
    try {
      const orientation = screen.orientation as ScreenOrientationWithLock | undefined;
      orientation?.unlock?.();
    } catch {
      // Ignore browsers that do not support orientation unlock
    }
  }, []);

  const exitFullscreenMode = useCallback(() => {
    nativeFullscreenEnteredRef.current = false;
    setIsFullscreen(false);
    setPreferLandscapeSession(false);
    setRotateHintDismissed(false);
    unlockOrientation();

    const doc = document as DocumentWithWebkitFullscreen;
    if (getNativeFullscreenElement()) {
      try {
        if (doc.exitFullscreen) {
          doc.exitFullscreen().catch(() => {});
        } else if (doc.webkitExitFullscreen) {
          doc.webkitExitFullscreen();
        }
      } catch {
        // Ignore exit errors
      }
    }
  }, [unlockOrientation]);

  useEffect(() => {
    if (isFullscreen) {
      prevBodyOverflowRef.current = document.body.style.overflow;
      document.body.style.overflow = "hidden";
      document.body.classList.add("game-fullscreen-active");
    } else {
      document.body.style.overflow = prevBodyOverflowRef.current;
      document.body.classList.remove("game-fullscreen-active");
    }

    return () => {
      document.body.style.overflow = prevBodyOverflowRef.current;
      document.body.classList.remove("game-fullscreen-active");
    };
  }, [isFullscreen]);

  useEffect(() => {
    const handleFullscreenChange = () => {
      const activeEl = getNativeFullscreenElement();
      if (activeEl) {
        nativeFullscreenEnteredRef.current = true;
        setIsFullscreen(true);
      } else if (nativeFullscreenEnteredRef.current) {
        nativeFullscreenEnteredRef.current = false;
        setIsFullscreen(false);
        setPreferLandscapeSession(false);
        setRotateHintDismissed(false);
        unlockOrientation();
      }
    };

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape" && isFullscreen) {
        exitFullscreenMode();
      }
    };

    document.addEventListener("fullscreenchange", handleFullscreenChange);
    document.addEventListener("webkitfullscreenchange", handleFullscreenChange);
    window.addEventListener("keydown", handleKeyDown);

    return () => {
      document.removeEventListener("fullscreenchange", handleFullscreenChange);
      document.removeEventListener("webkitfullscreenchange", handleFullscreenChange);
      window.removeEventListener("keydown", handleKeyDown);
    };
  }, [isFullscreen, exitFullscreenMode, unlockOrientation]);

  const enterFullscreenMode = useCallback(
    async (wantLandscape: boolean) => {
      const container = containerRef.current as FullscreenElementWithWebkit | null;
      if (!container) return;

      const isMobileViewport =
        window.matchMedia("(max-width: 767px)").matches || navigator.maxTouchPoints > 0;
      const shouldRequestLandscape =
        wantLandscape || (isMobileViewport && game.preferredOrientation === "landscape");

      setIsFullscreen(true);
      setPreferLandscapeSession(shouldRequestLandscape);
      setRotateHintDismissed(false);

      try {
        if (container.requestFullscreen) {
          await container.requestFullscreen();
          nativeFullscreenEnteredRef.current = true;
        } else if (container.webkitRequestFullscreen) {
          await container.webkitRequestFullscreen();
          nativeFullscreenEnteredRef.current = true;
        }
      } catch {
        // Fallback CSS viewport overlay remains active (e.g., iOS Safari)
      }

      if (shouldRequestLandscape) {
        try {
          const orientation = screen.orientation as ScreenOrientationWithLock | undefined;
          if (orientation?.lock) {
            await orientation.lock("landscape");
          }
        } catch {
          // Orientation lock rejected or unsupported; portrait hint banner will guide user
        }
      }

      // Notify embedded iframe to recalculate canvas dimensions
      try {
        iframeRef.current?.contentWindow?.dispatchEvent(new Event("resize"));
      } catch {
        // Ignore cross-origin restrictions
      }
    },
    [game.preferredOrientation]
  );

  const syncIframeLanguage = useCallback((targetLang: "id" | "en") => {
    try {
      iframeRef.current?.contentWindow?.postMessage(
        { type: "LANG_CHANGE", lang: targetLang },
        window.location.origin
      );
    } catch {
      // Ignore cross-origin or unmounted iframe errors
    }
  }, []);

  useEffect(() => {
    syncIframeLanguage(lang);
  }, [lang, syncIframeLanguage]);

  const handleToggleFavorite = () => {
    const next = toggleLocalFavorite(game.id);
    setIsFavorite(next);
    setToastMessage(next ? t.favorites.addedToFavorites : t.favorites.removedFromFavorites);
    setShowToast(true);
    setTimeout(() => setShowToast(false), 2000);
  };

  const handleFullscreen = () => {
    if (isFullscreen) {
      exitFullscreenMode();
    } else {
      void enterFullscreenMode(false);
    }
  };

  const handleLandscapeFullscreen = () => {
    if (isFullscreen && preferLandscapeSession) {
      exitFullscreenMode();
    } else {
      void enterFullscreenMode(true);
    }
  };

  const handleReload = () => {
    hasTrackedStartRef.current = false;
    if (iframeRef.current) {
      iframeRef.current.src = iframeRef.current.src;
    }
  };

  const handleShare = () => {
    const shareUrl =
      typeof window !== "undefined"
        ? window.location.href
        : `https://teknotama.com/games/play/${game.slug}`;
    if (navigator.share) {
      navigator
        .share({
          title: `${game.title} - Tekno Game`,
          text: `Mainkan ${game.title} di Tekno Game resmi PT Teknotama Prakarsa Mulia:`,
          url: shareUrl,
        })
        .catch(() => {});
    } else if (navigator.clipboard) {
      navigator.clipboard.writeText(shareUrl);
      setToastMessage(t.play.linkCopied);
      setShowToast(true);
      setTimeout(() => setShowToast(false), 2000);
    }
  };

  const basePath = process.env.NEXT_PUBLIC_BASE_PATH ?? "/games";
  const gameSrc = `${basePath}${game.gamePath.startsWith("/") ? game.gamePath : `/${game.gamePath}`}`;
  const showRotateBanner =
    isFullscreen && preferLandscapeSession && isPortrait && !rotateHintDismissed;

  return (
    <div className="flex flex-col gap-3 relative min-w-0">
      {/* Toast Notifikasi */}
      {showToast && (
        <div className="fixed top-20 left-1/2 -translate-x-1/2 z-50 glass-modal-clean px-4 py-2 rounded-xl text-white text-xs font-medium shadow-xl flex items-center gap-2">
          <Check className="w-4 h-4 text-[#d9141d]" />
          <span>{toastMessage}</span>
        </div>
      )}

      {/* Kontainer Layar Permainan (Dual-Layer Fullscreen: Native API + CSS Viewport Fallback) */}
      <div
        ref={containerRef}
        suppressHydrationWarning
        data-grammarly-skip="true"
        data-enable-grammarly="false"
        data-fullscreen={isFullscreen ? "true" : "false"}
        className={`game-frame-container overflow-hidden shadow-lg transition-all overscroll-contain touch-manipulation ${
          isFullscreen
            ? "fixed inset-0 z-[9999] w-screen h-[100dvh] rounded-none border-0 bg-black"
            : "relative w-full h-[min(78dvh,660px)] min-h-[540px] sm:h-[580px] md:h-[620px] rounded-2xl bg-black/60 border border-white/10"
        }`}
      >
        <iframe
          ref={iframeRef}
          src={gameSrc}
          title={game.title}
          loading="lazy"
          onLoad={() => {
            syncIframeLanguage(lang);
            if (!hasTrackedStartRef.current) {
              hasTrackedStartRef.current = true;
              trackGameEvent("game_start", {
                game_slug: game.slug,
                game_category: game.category,
                game_title: game.title,
              });
            }
          }}
          className="w-full h-full border-0 select-none block"
          allow="autoplay; fullscreen; pointer-lock"
          sandbox="allow-scripts allow-same-origin allow-pointer-lock"
        />

        {/* Floating Controls Aman Safe-Area Saat Fullscreen Aktif */}
        {isFullscreen && (
          <div
            data-testid="fullscreen-floating-controls"
            className="fixed z-[10000] flex items-center gap-2"
            style={{
              top: "max(12px, env(safe-area-inset-top))",
              right: "max(12px, env(safe-area-inset-right))",
            }}
          >
            <button
              type="button"
              onClick={handleReload}
              aria-label={t.play.reload}
              className="min-h-10 min-w-10 px-2.5 py-2 rounded-xl bg-black/75 hover:bg-black/90 border border-white/20 text-white backdrop-blur-md shadow-lg transition-colors cursor-pointer flex items-center justify-center"
            >
              <RotateCcw className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={exitFullscreenMode}
              aria-label={t.play.exitFullscreen}
              className="min-h-10 px-3 py-2 rounded-xl bg-[#d9141d] hover:bg-[#b51018] border border-white/20 text-white text-xs font-semibold shadow-lg transition-colors cursor-pointer flex items-center gap-1.5"
            >
              <Minimize2 className="w-4 h-4 shrink-0" />
              <span>{t.play.exitShort}</span>
            </button>
          </div>
        )}

        {/* Banner Petunjuk Rotasi Landscape (Non-Emoji, Tanpa Memutar Iframe) */}
        {showRotateBanner && (
          <div
            role="status"
            data-testid="landscape-rotate-hint"
            className="fixed left-1/2 -translate-x-1/2 z-[10000] w-[calc(100%-1.5rem)] max-w-md rounded-xl bg-black/85 border border-white/20 text-white px-3.5 py-2.5 shadow-xl backdrop-blur-md flex items-center gap-2.5"
            style={{
              bottom: "max(14px, env(safe-area-inset-bottom))",
            }}
          >
            <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-[#d9141d]/90 text-white">
              <RotateCw className="w-4 h-4" />
            </div>
            <p className="text-xs leading-snug text-white/95 flex-1">{t.play.rotateHint}</p>
            <button
              type="button"
              onClick={() => setRotateHintDismissed(true)}
              aria-label={t.play.dismiss}
              className="min-h-9 min-w-9 flex items-center justify-center rounded-lg text-white/80 hover:text-white hover:bg-white/10 transition-colors cursor-pointer shrink-0"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        )}

        {/* Overlay Skor Selesai */}
        {lastScore !== null && (
          <div
            className="absolute top-4 left-1/2 z-30 flex w-[calc(100%-1.5rem)] max-w-md -translate-x-1/2 flex-wrap items-center gap-3 rounded-2xl border border-[#d9141d]/50 p-3 shadow-xl sm:flex-nowrap sm:gap-4 sm:p-4"
            style={{ background: "#101010", color: "#fffafa" }}
          >
            <div className="flex min-w-0 flex-1 items-center gap-3">
              <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-[#d9141d] text-[#fffafa]">
                <Trophy className="w-5 h-5" />
              </div>
              <div className="min-w-0">
                <span className="block text-xs" style={{ color: "#fffafa" }}>
                  {lang === "en" ? "Game Over! Score:" : "Permainan selesai! Skor:"}
                </span>
                <span className="whitespace-nowrap text-lg font-bold">
                  <span style={{ color: "#ff6b70" }}>
                    {lastScore.toLocaleString(lang === "en" ? "en-US" : "id-ID")}
                  </span>
                  <span className="ml-1" style={{ color: "#fffafa" }}>
                    {t.leaderboard.points}
                  </span>
                </span>
              </div>
            </div>
            <div className="ml-auto flex shrink-0 items-center gap-2">
              <button
                type="button"
                onClick={() => onOpenLeaderboard?.()}
                className="min-h-11 whitespace-nowrap rounded-lg px-3 btn-primary-clean text-xs font-semibold shadow-sm cursor-pointer"
              >
                {lang === "en" ? "View Records" : "Lihat Rekor"}
              </button>
              <button
                type="button"
                onClick={() => setLastScore(null)}
                className="flex min-h-11 min-w-11 items-center justify-center rounded-lg transition-colors hover:bg-white/10 cursor-pointer"
                style={{ color: "#fffafa" }}
                aria-label={lang === "en" ? "Close" : "Tutup"}
              >
                <X className="w-4 h-4" />
              </button>
            </div>
          </div>
        )}
      </div>

      {/* Bilah Kontrol Responsif (0 Overflow di 360px, Touch Target >= 40x40px) */}
      <div className="rounded-2xl card-natural p-3 sm:p-4 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div className="flex items-center gap-3 min-w-0">
          <div className="w-9 h-9 rounded-xl bg-white/10 flex items-center justify-center shrink-0">
            <CategoryIcon category={game.category} className="h-5 w-5" />
          </div>
          <div className="min-w-0">
            <h1 className="font-heading text-sm sm:text-base font-semibold text-white leading-tight truncate">
              {game.title}
            </h1>
            <span className="text-[11px] text-white/60 capitalize">
              {getLocalizedCategoryLabel(game.category, lang)}
            </span>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-1.5 sm:gap-2">
          {/* Tombol Favorit */}
          <button
            type="button"
            onClick={handleToggleFavorite}
            aria-label={isFavorite ? t.favorites.removeFromFavorites : t.play.favorite}
            aria-pressed={isFavorite}
            className={`favorite-toggle min-h-10 min-w-10 sm:min-h-11 sm:min-w-11 p-2.5 rounded-xl border transition-colors cursor-pointer flex items-center justify-center ${
              isFavorite
                ? "bg-[#d9141d] border-[#d9141d] text-white"
                : "bg-white/10 border-white/10 text-slate-300 hover:text-white hover:bg-white/15"
            }`}
          >
            <Heart className={`w-4 h-4 ${isFavorite ? "fill-white text-white" : ""}`} />
          </button>

          {/* Tombol Bagikan */}
          <button
            type="button"
            onClick={handleShare}
            aria-label={t.play.share}
            className="min-h-10 min-w-10 sm:min-h-11 sm:min-w-11 p-2.5 rounded-xl bg-white/10 border border-white/10 text-slate-300 hover:text-white hover:bg-white/15 transition-colors cursor-pointer flex items-center justify-center"
          >
            <Share2 className="w-4 h-4" />
          </button>

          {/* Tombol Muat Ulang */}
          <button
            type="button"
            onClick={handleReload}
            aria-label={t.play.reload}
            className="min-h-10 min-w-10 sm:min-h-11 sm:min-w-11 p-2.5 rounded-xl bg-white/10 border border-white/10 text-slate-300 hover:text-white hover:bg-white/15 transition-colors cursor-pointer flex items-center justify-center"
          >
            <RotateCcw className="w-4 h-4" />
          </button>

          {/* Tombol Landscape Fullscreen */}
          <button
            type="button"
            onClick={handleLandscapeFullscreen}
            aria-label={t.play.landscapeFullscreen}
            data-testid="btn-landscape-fullscreen"
            className="min-h-10 sm:min-h-11 px-3 py-2 rounded-xl bg-white/10 border border-white/15 text-slate-200 hover:text-white hover:bg-white/15 text-xs font-semibold flex items-center gap-1.5 transition-colors cursor-pointer"
          >
            <span className="relative inline-flex items-center">
              <Smartphone className="w-4 h-4 -rotate-90" />
            </span>
            <RotateCw className="w-3.5 h-3.5" />
            <span className="whitespace-nowrap">{t.play.landscapeFullscreen}</span>
          </button>

          {/* Tombol Layar Penuh Standar */}
          <button
            type="button"
            onClick={handleFullscreen}
            aria-label={isFullscreen ? t.play.exitFullscreen : t.play.fullscreen}
            data-testid="btn-standard-fullscreen"
            className="min-h-10 min-w-10 sm:min-h-11 sm:min-w-11 px-3 sm:px-3.5 py-2 rounded-xl btn-primary-clean text-xs font-semibold flex items-center gap-1.5 cursor-pointer"
          >
            {isFullscreen ? (
              <>
                <Minimize2 className="w-4 h-4" />
                <span className="hidden sm:inline">{t.play.exitFullscreen}</span>
              </>
            ) : (
              <>
                <Maximize2 className="w-4 h-4" />
                <span className="hidden sm:inline">{t.play.fullscreen}</span>
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
}
