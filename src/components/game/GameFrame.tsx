"use client";

import React, { useState, useEffect, useRef } from "react";
import { Game } from "@/types/game";
import {
  Maximize,
  Minimize,
  RotateCcw,
  Heart,
  Share2,
  Trophy,
  Check,
  X,
} from "lucide-react";
import { getCategoryLabel } from "@/lib/games-data";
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

export default function GameFrame({ game, onOpenLeaderboard }: GameFrameProps) {
  const { lang, t } = useTranslation();
  const containerRef = useRef<HTMLDivElement>(null);
  const iframeRef = useRef<HTMLIFrameElement>(null);
  const hasTrackedStartRef = useRef(false);
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [isPseudoFullscreen, setIsPseudoFullscreen] = useState(false);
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
        msgType === "GAME_COMPLETE"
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
    const handleFullscreenChange = () => {
      const nativeFs = !!document.fullscreenElement;
      setIsFullscreen(nativeFs);
      if (!nativeFs) setIsPseudoFullscreen(false);
    };
    document.addEventListener("fullscreenchange", handleFullscreenChange);
    return () => document.removeEventListener("fullscreenchange", handleFullscreenChange);
  }, []);

  // Lock body scroll saat pseudo-fullscreen aktif (Safari iOS / Webview fallback)
  useEffect(() => {
    if (!isPseudoFullscreen) return;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.body.style.overflow = prevOverflow;
    };
  }, [isPseudoFullscreen]);

  const syncIframeLanguage = React.useCallback(
    (targetLang: "id" | "en") => {
      try {
        iframeRef.current?.contentWindow?.postMessage(
          { type: "LANG_CHANGE", lang: targetLang },
          window.location.origin
        );
      } catch {
        // Ignore cross-origin or unmounted iframe errors
      }
    },
    []
  );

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

  const isAnyFullscreen = isFullscreen || isPseudoFullscreen;

  const handleFullscreen = () => {
    if (!containerRef.current) return;
    if (isPseudoFullscreen) {
      setIsPseudoFullscreen(false);
      return;
    }
    if (!document.fullscreenElement) {
      const el = containerRef.current as HTMLDivElement & {
        webkitRequestFullscreen?: () => Promise<void> | void;
      };
      if (typeof el.requestFullscreen === "function") {
        el.requestFullscreen().catch(() => {
          setIsPseudoFullscreen(true);
        });
      } else if (typeof el.webkitRequestFullscreen === "function") {
        try {
          el.webkitRequestFullscreen();
        } catch {
          setIsPseudoFullscreen(true);
        }
      } else {
        setIsPseudoFullscreen(true);
      }
    } else {
      document.exitFullscreen().catch(() => {
        setIsPseudoFullscreen(false);
      });
    }
  };

  const handleReload = () => {
    hasTrackedStartRef.current = false;
    if (iframeRef.current) {
      iframeRef.current.src = iframeRef.current.src;
    }
  };

  const handleShare = () => {
    const shareUrl = typeof window !== "undefined" ? window.location.href : `https://teknotama.com/games/play/${game.slug}`;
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

  return (
    <div className="flex flex-col gap-3 relative">
      {/* Toast Notifikasi */}
      {showToast && (
        <div className="fixed top-20 left-1/2 -translate-x-1/2 z-50 glass-modal-clean px-4 py-2 rounded-xl text-white text-xs font-medium shadow-xl flex items-center gap-2">
          <Check className="w-4 h-4 text-[#d9141d]" />
          <span>{toastMessage}</span>
        </div>
      )}

      {/* Kontainer Layar Permainan (Iframe) */}
      <div
        ref={containerRef}
        suppressHydrationWarning
        data-grammarly-skip="true"
        data-enable-grammarly="false"
        className={`relative w-full overflow-hidden bg-black/60 border border-white/10 shadow-lg transition-all overscroll-contain touch-manipulation ${
          isPseudoFullscreen
            ? "fixed inset-0 z-[100] h-[100dvh] w-screen rounded-none border-0 bg-black"
            : isFullscreen
              ? "h-[100dvh] rounded-none border-0"
              : "rounded-2xl h-[min(78dvh,660px)] min-h-[540px] sm:h-[580px] md:h-[620px]"
        }`}
      >
        {isPseudoFullscreen && (
          <button
            type="button"
            onClick={() => setIsPseudoFullscreen(false)}
            aria-label={t.play.exitFullscreen}
            className="absolute top-3 right-3 z-40 inline-flex min-h-10 items-center gap-1.5 rounded-full border border-white/25 bg-black/75 px-3 py-1.5 text-xs font-semibold text-white shadow-lg backdrop-blur-sm cursor-pointer"
          >
            <Minimize className="w-3.5 h-3.5" />
            <span>{t.play.exitFullscreen}</span>
          </button>
        )}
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
          className="w-full h-full border-0 select-none"
          allow="autoplay; fullscreen; pointer-lock"
          sandbox="allow-scripts allow-same-origin allow-pointer-lock"
        />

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
                <span className="block text-xs" style={{ color: "#fffafa" }}>{lang === "en" ? "Game Over! Score:" : "Permainan selesai! Skor:"}</span>
                <span className="whitespace-nowrap text-lg font-bold">
                  <span style={{ color: "#ff6b70" }}>{lastScore.toLocaleString(lang === "en" ? "en-US" : "id-ID")}</span>
                  <span className="ml-1" style={{ color: "#fffafa" }}>{t.leaderboard.points}</span>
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

      {/* Bilah Kontrol Bersih & Alami */}
      <div className="rounded-2xl card-natural p-3 sm:p-4 flex items-center justify-between gap-3">
        <div className="flex items-center gap-3 min-w-0">
          <div className="w-9 h-9 rounded-xl bg-white/10 flex items-center justify-center shrink-0">
            <CategoryIcon
              category={game.category}
              className="h-5 w-5"
            />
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

        <div className="flex items-center gap-1.5 sm:gap-2 shrink-0">
          {/* Tombol Favorit */}
          <button
            type="button"
            onClick={handleToggleFavorite}
            aria-label={isFavorite ? t.favorites.removeFromFavorites : t.play.favorite}
            aria-pressed={isFavorite}
            className={`favorite-toggle min-h-11 min-w-11 p-2.5 rounded-xl border transition-colors cursor-pointer flex items-center justify-center ${
              isFavorite
                ? "bg-[#d9141d] border-[#d9141d] text-white"
                : "bg-white/10 border-white/10 text-slate-300 hover:text-white hover:bg-white/15"
            }`}
          >
            <Heart
              className={`w-4 h-4 ${
                isFavorite ? "fill-white text-white" : ""
              }`}
            />
          </button>

          {/* Tombol Bagikan */}
          <button
            type="button"
            onClick={handleShare}
            aria-label={t.play.share}
            className="min-h-11 min-w-11 p-2.5 rounded-xl bg-white/10 border border-white/10 text-slate-300 hover:text-white hover:bg-white/15 transition-colors cursor-pointer flex items-center justify-center"
          >
            <Share2 className="w-4 h-4" />
          </button>

          {/* Tombol Muat Ulang */}
          <button
            type="button"
            onClick={handleReload}
            aria-label={t.play.reload}
            className="min-h-11 min-w-11 p-2.5 rounded-xl bg-white/10 border border-white/10 text-slate-300 hover:text-white hover:bg-white/15 transition-colors cursor-pointer flex items-center justify-center"
          >
            <RotateCcw className="w-4 h-4" />
          </button>

          {/* Tombol Layar Penuh */}
          <button
            type="button"
            onClick={handleFullscreen}
            aria-label={isAnyFullscreen ? t.play.exitFullscreen : t.play.fullscreen}
            className="min-h-11 min-w-11 px-3.5 py-2 rounded-xl btn-primary-clean text-xs font-semibold flex items-center gap-1.5 cursor-pointer"
          >
            {isAnyFullscreen ? (
              <>
                <Minimize className="w-4 h-4" />
                <span className="hidden sm:inline">{t.play.exitFullscreen}</span>
              </>
            ) : (
              <>
                <Maximize className="w-4 h-4" />
                <span className="hidden sm:inline">{t.play.fullscreen}</span>
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
}
