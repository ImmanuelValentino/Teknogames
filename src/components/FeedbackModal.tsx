"use client";

import React, { useState, useEffect, useCallback } from "react";
import {
  X,
  Bug,
  Gamepad2,
  Lightbulb,
  MessageCircle,
  Star,
  Send,
  Loader2,
  CheckCircle2,
  AlertCircle,
  RotateCcw,
} from "lucide-react";
import { INITIAL_GAMES } from "@/lib/games-data";
import { useTranslation } from "@/lib/i18n";

const OPEN_FEEDBACK_EVENT = "teknogame-open-feedback";
const MAX_MESSAGE_LENGTH = 1000;

type FeedbackCategory = "bug" | "request" | "feature" | "other";

export function openFeedbackModal(gameSlug?: string): void {
  if (typeof window === "undefined") return;
  window.dispatchEvent(
    new CustomEvent(OPEN_FEEDBACK_EVENT, {
      detail: { gameSlug: gameSlug || "" },
    })
  );
}

function detectSlugFromPath(): string {
  if (typeof window === "undefined") return "";
  const match = window.location.pathname.match(/\/play\/([^/?#]+)/);
  if (!match) return "";
  const slug = decodeURIComponent(match[1]);
  return INITIAL_GAMES.some((g) => g.slug === slug) ? slug : "";
}

function getActiveTheme(): "dark" | "light" {
  if (typeof document === "undefined") return "dark";
  return document.documentElement.dataset.theme === "dark" ? "dark" : "light";
}

export default function FeedbackModal() {
  const { lang, t } = useTranslation();
  const [isOpen, setIsOpen] = useState(false);
  const [theme, setTheme] = useState<"dark" | "light">("dark");

  const [category, setCategory] = useState<FeedbackCategory>("bug");
  const [rating, setRating] = useState<number>(0);
  const [hoverRating, setHoverRating] = useState<number>(0);
  const [selectedGame, setSelectedGame] = useState<string>("");
  const [message, setMessage] = useState<string>("");
  const [contact, setContact] = useState<string>("");
  const [botcheck, setBotcheck] = useState<boolean>(false);

  const [validationError, setValidationError] = useState<string>("");
  const [submitError, setSubmitError] = useState<string>("");
  const [isSubmitting, setIsSubmitting] = useState<boolean>(false);
  const [isSuccess, setIsSuccess] = useState<boolean>(false);

  const resetForm = useCallback((defaultSlug = "") => {
    setCategory("bug");
    setRating(0);
    setHoverRating(0);
    setSelectedGame(defaultSlug);
    setMessage("");
    setContact("");
    setBotcheck(false);
    setValidationError("");
    setSubmitError("");
    setIsSubmitting(false);
    setIsSuccess(false);
  }, []);

  useEffect(() => {
    const syncTheme = () => setTheme(getActiveTheme());
    syncTheme();

    const observer = new MutationObserver(syncTheme);
    observer.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["data-theme"],
    });

    const handleOpen = (ev: Event) => {
      const detail = (ev as CustomEvent<{ gameSlug?: string }>).detail;
      const slug = detail?.gameSlug || detectSlugFromPath();
      syncTheme();
      resetForm(slug);
      setIsOpen(true);
    };

    window.addEventListener(OPEN_FEEDBACK_EVENT, handleOpen);
    return () => {
      observer.disconnect();
      window.removeEventListener(OPEN_FEEDBACK_EVENT, handleOpen);
    };
  }, [resetForm]);

  useEffect(() => {
    if (!isOpen) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape" && !isSubmitting) {
        setIsOpen(false);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [isOpen, isSubmitting]);

  if (!isOpen) return null;

  const isDark = theme === "dark";
  const activeStar = hoverRating || rating;
  const ratingLabels = t.feedback.ratingLabels as Record<number, string>;

  const categoryOptions: Array<{
    id: FeedbackCategory;
    label: string;
    icon: React.ReactNode;
  }> = [
    { id: "bug", label: t.feedback.categories.bug, icon: <Bug className="w-3.5 h-3.5 shrink-0" /> },
    { id: "request", label: t.feedback.categories.request, icon: <Gamepad2 className="w-3.5 h-3.5 shrink-0" /> },
    { id: "feature", label: t.feedback.categories.feature, icon: <Lightbulb className="w-3.5 h-3.5 shrink-0" /> },
    { id: "other", label: t.feedback.categories.other, icon: <MessageCircle className="w-3.5 h-3.5 shrink-0" /> },
  ];

  const handleClose = () => {
    if (isSubmitting) return;
    setIsOpen(false);
  };

  const handleSubmit = async (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    if (isSubmitting) return;

    setValidationError("");
    setSubmitError("");

    if (botcheck) {
      setIsSuccess(true);
      return;
    }

    if (rating < 1 || rating > 5) {
      setValidationError(t.feedback.validationRating);
      return;
    }

    const trimmedMsg = message.trim();
    if (!trimmedMsg) {
      setValidationError(t.feedback.validationMessage);
      return;
    }

    const accessKey = (process.env.NEXT_PUBLIC_WEB3FORMS_ACCESS_KEY || "").trim();
    if (!accessKey) {
      setSubmitError(t.feedback.missingKeyError);
      return;
    }

    const matchedGame = INITIAL_GAMES.find((g) => g.slug === selectedGame);
    const gameDisplay = matchedGame ? matchedGame.title : t.feedback.generalPortalOption;
    const categoryDisplay = t.feedback.categories[category];
    const ratingText = ratingLabels[rating] || `${rating}/5`;
    const isMobile = typeof window !== "undefined" && window.innerWidth < 768;
    const deviceInfo =
      typeof window !== "undefined"
        ? `${window.innerWidth}x${window.innerHeight} (${isMobile ? "Mobile" : "Desktop"})`
        : "Unknown";

    const payload = {
      access_key: accessKey,
      subject: `[Teknogames Feedback - ${categoryDisplay}] ${gameDisplay} (Rating: ${rating}/5)`,
      from_name: "Teknogames Portal",
      category: categoryDisplay,
      rating: ratingText,
      game: gameDisplay,
      message: trimmedMsg,
      contact: contact.trim() || "-",
      page_url: typeof window !== "undefined" ? window.location.href : "",
      device_info: deviceInfo,
      language: lang.toUpperCase(),
      botcheck: false,
    };

    setIsSubmitting(true);
    try {
      const response = await fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify(payload),
      });

      const data = await response.json().catch(() => null);
      if (response.ok && data && data.success) {
        setIsSuccess(true);
      } else {
        setSubmitError(
          (data && typeof data.message === "string" && data.message) || t.feedback.submitError
        );
      }
    } catch {
      setSubmitError(t.feedback.submitError);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-3 sm:p-4 bg-black/75 backdrop-blur-sm"
      role="dialog"
      aria-modal="true"
      aria-labelledby="feedback-modal-title"
      onClick={(e) => {
        if (e.target === e.currentTarget) handleClose();
      }}
    >
      <div
        className={`w-[calc(100%-0.5rem)] max-w-lg max-h-[90dvh] overflow-y-auto rounded-2xl border shadow-2xl transition-colors ${
          isDark
            ? "bg-[#292a31] border-white/15 text-[#f3f4f6]"
            : "bg-[#fffafa] border-[#d6c9cb] text-[#161616]"
        }`}
      >
        {/* Header */}
        <div
          className={`sticky top-0 z-10 flex items-start justify-between gap-3 px-4 py-3.5 sm:px-5 sm:py-4 border-b ${
            isDark
              ? "bg-[#292a31]/95 border-white/10"
              : "bg-[#fffafa]/95 border-[#e5d9db]"
          }`}
        >
          <div className="min-w-0">
            <h2
              id="feedback-modal-title"
              className={`font-heading text-base sm:text-lg font-bold leading-tight ${
                isDark ? "text-white" : "text-[#161616]"
              }`}
            >
              {t.feedback.modalTitle}
            </h2>
            <p
              className={`text-xs mt-0.5 leading-snug ${
                isDark ? "text-slate-300" : "text-[#68595c]"
              }`}
            >
              {t.feedback.modalSubtitle}
            </p>
          </div>
          <button
            type="button"
            onClick={handleClose}
            disabled={isSubmitting}
            aria-label={t.feedback.closeLabel}
            className={`flex h-10 w-10 shrink-0 items-center justify-center rounded-full border transition-colors ${
              isDark
                ? "border-white/10 bg-white/5 text-slate-300 hover:text-white hover:bg-white/10"
                : "border-[#dfd3d5] bg-[#f4ecee] text-[#55474a] hover:text-[#161616] hover:bg-[#eadcdf]"
            }`}
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Body */}
        <div className="p-4 sm:p-5">
          {isSuccess ? (
            <div className="py-6 text-center space-y-4">
              <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-full bg-emerald-500/15 border border-emerald-500/35 text-emerald-500">
                <CheckCircle2 className="w-7 h-7" />
              </div>
              <div className="space-y-1.5">
                <h3
                  className={`font-heading text-lg font-bold ${
                    isDark ? "text-white" : "text-[#161616]"
                  }`}
                >
                  {t.feedback.successTitle}
                </h3>
                <p
                  className={`text-xs sm:text-sm max-w-sm mx-auto leading-relaxed ${
                    isDark ? "text-slate-300" : "text-[#68595c]"
                  }`}
                >
                  {t.feedback.successDesc}
                </p>
              </div>
              <button
                type="button"
                onClick={handleClose}
                className="inline-flex min-h-11 items-center justify-center rounded-xl bg-[#d9141d] px-6 py-2.5 text-sm font-semibold text-white hover:bg-[#b81118] transition-colors"
              >
                {t.feedback.closeButton}
              </button>
            </div>
          ) : (
            <form onSubmit={handleSubmit} className="space-y-4" noValidate>
              {/* Hidden Honeypot Web3Forms */}
              <input
                type="checkbox"
                name="botcheck"
                checked={botcheck}
                onChange={(e) => setBotcheck(e.target.checked)}
                className="hidden"
                tabIndex={-1}
                autoComplete="off"
                aria-hidden="true"
              />

              {/* 1. Kategori */}
              <div className="space-y-2">
                <label
                  className={`block text-xs font-bold uppercase tracking-wider ${
                    isDark ? "text-slate-200" : "text-[#3f3436]"
                  }`}
                >
                  {t.feedback.categoryLabel} <span className="text-[#d9141d]">*</span>
                </label>
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                  {categoryOptions.map((opt) => {
                    const active = category === opt.id;
                    return (
                      <button
                        key={opt.id}
                        type="button"
                        onClick={() => setCategory(opt.id)}
                        aria-pressed={active}
                        className={`flex min-h-10 items-center justify-center gap-1.5 rounded-xl border px-2.5 py-2 text-xs font-semibold transition-all ${
                          active
                            ? "border-[#d9141d] bg-[#d9141d] text-white shadow-sm"
                            : isDark
                            ? "border-white/12 bg-black/25 text-slate-200 hover:border-white/30 hover:bg-white/10"
                            : "border-[#d8cbcd] bg-[#f7eff0] text-[#3a2f31] hover:border-[#ce7c8a] hover:bg-[#f0e3e5]"
                        }`}
                      >
                        {opt.icon}
                        <span className="truncate">{opt.label}</span>
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* 2. Rating Kepuasan (WAJIB) */}
              <div className="space-y-1.5">
                <div className="flex items-center justify-between gap-2">
                  <label
                    className={`block text-xs font-bold uppercase tracking-wider ${
                      isDark ? "text-slate-200" : "text-[#3f3436]"
                    }`}
                  >
                    {t.feedback.ratingLabel} <span className="text-[#d9141d]">*</span>
                  </label>
                  <span
                    className={`text-xs font-semibold ${
                      activeStar > 0
                        ? isDark
                          ? "text-[#ffd166]"
                          : "text-[#b45309]"
                        : isDark
                        ? "text-slate-400"
                        : "text-[#68595c]"
                    }`}
                  >
                    {activeStar > 0 ? ratingLabels[activeStar] : t.feedback.ratingRequiredHint}
                  </span>
                </div>
                <div
                  className={`flex items-center justify-center sm:justify-start gap-1.5 rounded-xl border px-3 py-1.5 ${
                    isDark
                      ? "border-white/10 bg-black/20"
                      : "border-[#dfd2d4] bg-[#f8f2f3]"
                  }`}
                  onMouseLeave={() => setHoverRating(0)}
                  role="radiogroup"
                  aria-label={t.feedback.ratingLabel}
                >
                  {[1, 2, 3, 4, 5].map((starValue) => {
                    const filled = starValue <= activeStar;
                    return (
                      <button
                        key={starValue}
                        type="button"
                        role="radio"
                        aria-checked={rating === starValue}
                        aria-label={ratingLabels[starValue]}
                        onMouseEnter={() => setHoverRating(starValue)}
                        onClick={() => {
                          setRating(starValue);
                          if (validationError) setValidationError("");
                        }}
                        className="flex min-w-[40px] min-h-[40px] items-center justify-center rounded-lg transition-transform hover:scale-110 active:scale-95 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#d9141d]"
                      >
                        <Star
                          className={`w-6 h-6 transition-colors ${
                            filled
                              ? "fill-amber-400 text-amber-400"
                              : isDark
                              ? "text-slate-500 hover:text-amber-300"
                              : "text-[#b8a9ac] hover:text-amber-500"
                          }`}
                        />
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* 3. Game Terkait */}
              <div className="space-y-1.5">
                <label
                  htmlFor="feedback-game-select"
                  className={`block text-xs font-bold uppercase tracking-wider ${
                    isDark ? "text-slate-200" : "text-[#3f3436]"
                  }`}
                >
                  {t.feedback.gameLabel}
                </label>
                <select
                  id="feedback-game-select"
                  value={selectedGame}
                  onChange={(e) => setSelectedGame(e.target.value)}
                  className={`w-full min-h-11 rounded-xl border px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#d9141d]/60 ${
                    isDark
                      ? "border-white/15 bg-[#1e1f25] text-white"
                      : "border-[#d6c9cb] bg-white text-[#161616]"
                  }`}
                >
                  <option value="">{t.feedback.generalPortalOption}</option>
                  {INITIAL_GAMES.map((g) => (
                    <option key={g.slug} value={g.slug}>
                      {g.title}
                    </option>
                  ))}
                </select>
              </div>

              {/* 4. Pesan / Detail */}
              <div className="space-y-1.5">
                <div className="flex items-center justify-between gap-2">
                  <label
                    htmlFor="feedback-message-input"
                    className={`block text-xs font-bold uppercase tracking-wider ${
                      isDark ? "text-slate-200" : "text-[#3f3436]"
                    }`}
                  >
                    {t.feedback.messageLabel} <span className="text-[#d9141d]">*</span>
                  </label>
                  <span
                    className={`text-[11px] font-mono tabular-nums ${
                      message.length >= MAX_MESSAGE_LENGTH
                        ? "text-[#d9141d] font-bold"
                        : isDark
                        ? "text-slate-400"
                        : "text-[#68595c]"
                    }`}
                  >
                    {message.length}/{MAX_MESSAGE_LENGTH}
                  </span>
                </div>
                <textarea
                  id="feedback-message-input"
                  rows={4}
                  maxLength={MAX_MESSAGE_LENGTH}
                  value={message}
                  onChange={(e) => {
                    setMessage(e.target.value.slice(0, MAX_MESSAGE_LENGTH));
                    if (validationError) setValidationError("");
                  }}
                  placeholder={t.feedback.placeholders[category]}
                  className={`w-full rounded-xl border px-3 py-2.5 text-sm leading-relaxed resize-y focus:outline-none focus:ring-2 focus:ring-[#d9141d]/60 ${
                    isDark
                      ? "border-white/15 bg-[#1e1f25] text-white placeholder-slate-400"
                      : "border-[#d6c9cb] bg-white text-[#161616] placeholder-[#8c7b7e]"
                  }`}
                />
              </div>

              {/* 5. Nama / Email Opsional */}
              <div className="space-y-1.5">
                <label
                  htmlFor="feedback-contact-input"
                  className={`block text-xs font-bold uppercase tracking-wider ${
                    isDark ? "text-slate-200" : "text-[#3f3436]"
                  }`}
                >
                  {t.feedback.contactLabel}
                </label>
                <input
                  id="feedback-contact-input"
                  type="text"
                  maxLength={120}
                  value={contact}
                  onChange={(e) => setContact(e.target.value)}
                  placeholder={t.feedback.contactPlaceholder}
                  className={`w-full min-h-11 rounded-xl border px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#d9141d]/60 ${
                    isDark
                      ? "border-white/15 bg-[#1e1f25] text-white placeholder-slate-400"
                      : "border-[#d6c9cb] bg-white text-[#161616] placeholder-[#8c7b7e]"
                  }`}
                />
              </div>

              {/* Validasi / Error Alert */}
              {(validationError || submitError) && (
                <div
                  role="alert"
                  className={`flex items-start justify-between gap-2.5 rounded-xl border p-3 text-xs leading-relaxed ${
                    isDark
                      ? "border-red-500/40 bg-red-950/50 text-red-200"
                      : "border-red-300 bg-red-50 text-red-800"
                  }`}
                >
                  <div className="flex items-start gap-2 min-w-0">
                    <AlertCircle className="w-4 h-4 shrink-0 mt-0.5 text-red-500" />
                    <span>{validationError || submitError}</span>
                  </div>
                  {submitError && (
                    <button
                      type="button"
                      onClick={() => handleSubmit()}
                      className="inline-flex shrink-0 items-center gap-1 rounded-lg border border-red-400/40 px-2.5 py-1 text-[11px] font-bold hover:bg-red-500/15 transition-colors"
                    >
                      <RotateCcw className="w-3 h-3" />
                      <span>{t.feedback.retryButton}</span>
                    </button>
                  )}
                </div>
              )}

              {/* Submit Action */}
              <div className="pt-1 flex items-center justify-end gap-2">
                <button
                  type="button"
                  onClick={handleClose}
                  disabled={isSubmitting}
                  className={`min-h-11 rounded-xl border px-4 py-2 text-xs sm:text-sm font-semibold transition-colors ${
                    isDark
                      ? "border-white/15 bg-white/5 text-slate-200 hover:bg-white/10"
                      : "border-[#d6c9cb] bg-[#f4ecee] text-[#3a2f31] hover:bg-[#eadcdf]"
                  }`}
                >
                  {t.feedback.closeButton}
                </button>
                <button
                  type="submit"
                  disabled={isSubmitting}
                  className="inline-flex min-h-11 items-center justify-center gap-2 rounded-xl bg-[#d9141d] px-5 py-2 text-xs sm:text-sm font-bold text-white shadow-sm hover:bg-[#b81118] disabled:opacity-60 disabled:cursor-not-allowed transition-colors"
                >
                  {isSubmitting ? (
                    <>
                      <Loader2 className="w-4 h-4 animate-spin" />
                      <span>{t.feedback.submittingButton}</span>
                    </>
                  ) : (
                    <>
                      <Send className="w-4 h-4" />
                      <span>{t.feedback.submitButton}</span>
                    </>
                  )}
                </button>
              </div>
            </form>
          )}
        </div>
      </div>
    </div>
  );
}
