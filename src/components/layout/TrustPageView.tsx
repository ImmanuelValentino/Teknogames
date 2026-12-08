"use client";

import React, { useState } from "react";
import Link from "next/link";
import {
  ShieldCheck,
  Mail,
  Building2,
  Scale,
  Cookie,
  Gamepad2,
  ExternalLink,
  Check,
  Copy,
  ChevronRight,
} from "lucide-react";
import { useTranslation } from "@/lib/i18n";

export type TrustPageKey = "about" | "privacy-policy" | "terms" | "contact";

interface TrustSection {
  title: string;
  paragraphs: string[];
  bullets?: string[];
  links?: { label: string; href: string; external?: boolean }[];
}

interface TrustContent {
  kicker: string;
  heading: string;
  headingAccent: string;
  subtitle: string;
  updatedAt: string;
  breadcrumbLabel: string;
  sections: TrustSection[];
  contactBoxTitle?: string;
  contactBoxDesc?: string;
}

const TRUST_CONTENT: Record<"id" | "en", Record<TrustPageKey, TrustContent>> = {
  id: {
    about: {
      kicker: "Profil Portal Resmi",
      heading: "Tentang",
      headingAccent: "Teknogames",
      subtitle:
        "Portal permainan web HTML5 gratis tanpa instalasi persembahan PT Teknotama Prakarsa Mulia untuk pengalaman bermain cepat di peramban desktop maupun ponsel.",
      updatedAt: "Terakhir diperbarui: 8 Desember 2026",
      breadcrumbLabel: "Tentang Teknogames",
      sections: [
        {
          title: "Visi & Misi Portal Permainan Ringan",
          paragraphs: [
            "Teknogames (teknotama.com/games/) dibangun oleh PT Teknotama Prakarsa Mulia sebagai ruang hiburan digital berbasis standar web modern (HTML5 Canvas, SVG, dan Web Audio API). Tujuan utama kami adalah menyediakan gim kasual, olahraga, teka-teki, dan arkade bernuansa Nusantara yang langsung berjalan di peramban tanpa memerlukan unduhan aplikasi tambahan, registrasi akun wajib, maupun perangkat berspesifikasi tinggi.",
            "Setiap permainan dikurasi dan dirancang agar hemat kuota data, responsif pada layar sentuh 360px hingga monitor desktop lebar, serta memiliki panduan kontrol dan mekanik yang transparan bagi seluruh kalangan pengguna.",
          ],
        },
        {
          title: "Karya Orisinal Bernuansa Budaya Nusantara",
          paragraphs: [
            "Selain menghadirkan gim mekanik klasik seperti teka-teki balok dan olahraga raket, tim pengembang Teknogames memadukan tema lokal Indonesia ke dalam rancangan permainan—mulai dari ketangkasan becak Malioboro, susunan batu candi, adu penalti stadion nasional, hingga keramaian pasar terapung Banjarmasin.",
          ],
          bullets: [
            "100% gratis dimainkan langsung di browser Chrome, Safari, Edge, dan Firefox modern.",
            "Tanpa paywall, tanpa kewajiban masuk akun (login), dan bebas ekstensi pihak ketiga.",
            "Audio sintetis berbasis Web Audio API yang dapat dimatikan kapan saja lewat tombol senyap.",
            "Pencatatan rekor skor pribadi dan daftar favorit tersimpan aman di penyimpanan lokal peramban pengguna.",
          ],
        },
        {
          title: "Dukungan Teknologi dari PT Teknotama Prakarsa Mulia",
          paragraphs: [
            "Teknogames dikelola sebagai properti web resmi di bawah infrastruktur PT Teknotama Prakarsa Mulia (teknotama.com), perusahaan penyedia layanan infrastruktur jaringan enterprise, komputasi awan, keamanan siber, dan pengembangan sistem perangkat lunak korporat di Indonesia.",
          ],
          links: [
            {
              label: "Jelajahi Koleksi Game Teknogames",
              href: "/",
              external: false,
            },
            {
              label: "Kunjungi Situs Resmi PT Teknotama Prakarsa Mulia",
              href: "https://teknotama.com/",
              external: true,
            },
            {
              label: "Baca Kebijakan Privasi & Cookie",
              href: "/privacy-policy",
              external: false,
            },
          ],
        },
      ],
    },
    "privacy-policy": {
      kicker: "Transparansi Data & Iklan",
      heading: "Kebijakan",
      headingAccent: "Privasi",
      subtitle:
        "Penjelasan mengenai pengelolaan penyimpanan lokal peramban, analitik kunjungan, serta penggunaan cookie periklanan Google AdSense pada portal Teknogames.",
      updatedAt: "Terakhir diperbarui: 8 Desember 2026",
      breadcrumbLabel: "Kebijakan Privasi",
      sections: [
        {
          title: "1. Data Pengguna & Tanpa Kewajiban Registrasi",
          paragraphs: [
            "Seluruh permainan di Teknogames (https://teknotama.com/games/) dapat dimainkan tanpa membuat akun dan tanpa mengirimkan data pribadi seperti nama lengkap, alamat email, atau kata sandi untuk fitur permainan standar.",
            "Preferensi tema tampilan (terang atau gelap), pilihan bahasa (Indonesia atau Inggris), daftar game favorit, dan rekor skor tertinggi (highscore) disimpan sepenuhnya secara lokal di peramban perangkat Anda menggunakan fitur browser Web Storage (localStorage).",
          ],
        },
        {
          title: "2. Cookie Iklan & Penggunaan Google AdSense",
          paragraphs: [
            "Untuk menjaga operasional server serta menghadirkan seluruh permainan secara gratis bagi pengunjung, portal Teknogames bekerja sama dengan mitra periklanan pihak ketiga termasuk Google AdSense (ID Penayang: ca-pub-2185327779136938).",
            "Vendor pihak ketiga, termasuk Google, menggunakan cookie untuk menayangkan iklan berdasarkan kunjungan pengguna sebelumnya ke situs web ini atau situs web lainnya di internet. Penggunaan cookie periklanan oleh Google memungkinkan Google dan mitranya menayangkan iklan yang relevan kepada pengguna berdasarkan riwayat kunjungan ke situs Teknotama dan/atau situs lain di web.",
          ],
          bullets: [
            "Pengguna dapat memilih untuk menonaktifkan iklan yang dipersonalisasi kapan saja melalui halaman Setelan Iklan Google (Ads Settings).",
            "Pengguna juga dapat meninjau kebijakan teknologi periklanan resmi Google atau menonaktifkan cookie vendor pihak ketiga melalui inisiatif opt-out industri periklanan seperti AboutAds.info.",
            "Menghapus atau memblokir cookie melalui pengaturan browser tidak akan menghalangi Anda untuk memainkan seluruh gim HTML5 di Teknogames.",
          ],
          links: [
            {
              label: "Kelola Preferensi Iklan di Google Ads Settings",
              href: "https://www.google.com/settings/ads",
              external: true,
            },
            {
              label: "Pelajari Cara Google Menggunakan Cookie Periklanan",
              href: "https://policies.google.com/technologies/ads",
              external: true,
            },
            {
              label: "Keluar dari Iklan Pihak Ketiga via AboutAds",
              href: "https://www.aboutads.info/choices/",
              external: true,
            },
          ],
        },
        {
          title: "3. Log Server & Keamanan Akses",
          paragraphs: [
            "Sebagaimana layanan web pada umumnya, server web kami mencatat log teknis standar sementara (seperti alamat IP teragregasi, jenis peramban, waktu akses, dan halaman perujuk) semata-mata untuk perlindungan terhadap lalu lintas otomatis berbahaya, pencegahan penyalahgunaan sistem, serta pemantauan kestabilan layanan.",
          ],
        },
        {
          title: "4. Hak Pengguna & Kontak Privasi",
          paragraphs: [
            "Anda dapat menghapus seluruh data skor lokal maupun cookie kapan saja melalui pengaturan riwayat dan privasi di peramban yang Anda gunakan. Jika Anda memiliki pertanyaan terkait kebijakan privasi ini atau penanganan data di situs Teknogames, silakan hubungi tim pengelola resmi melalui email admin@teknotama.com.",
          ],
          links: [
            {
              label: "Hubungi Tim Pengelola (admin@teknotama.com)",
              href: "/contact",
              external: false,
            },
            {
              label: "Lihat Syarat & Ketentuan Penggunaan",
              href: "/terms",
              external: false,
            },
          ],
        },
      ],
    },
    terms: {
      kicker: "Aturan Penggunaan Layanan",
      heading: "Syarat &",
      headingAccent: "Ketentuan",
      subtitle:
        "Ketentuan hukum penggunaan situs web, hak kekayaan intelektual permainan HTML5, serta batasan tanggung jawab layanan Teknogames.",
      updatedAt: "Terakhir diperbarui: 8 Desember 2026",
      breadcrumbLabel: "Syarat & Ketentuan",
      sections: [
        {
          title: "1. Penerimaan Ketentuan",
          paragraphs: [
            "Dengan mengakses, menjelajahi, atau memainkan permainan apa pun di portal Teknogames (https://teknotama.com/games/), Anda menyatakan telah membaca, memahami, dan menyetujui untuk terikat oleh Syarat dan Ketentuan ini beserta Kebijakan Privasi kami.",
          ],
        },
        {
          title: "2. Lisensi Penggunaan Pribadi Non-Komersial",
          paragraphs: [
            "Seluruh permainan HTML5, kode sumber antarmuka, aset grafis, audio sintetis, panduan permainan, dan teks editorial yang dipublikasikan di Teknogames dimiliki atau dilisensikan secara sah kepada PT Teknotama Prakarsa Mulia.",
          ],
          bullets: [
            "Anda diizinkan mengakses dan memainkan permainan secara gratis untuk keperluan hiburan pribadi dan edukasi.",
            "Dilarang menyalin massal, melakukan scraping otomatis, memodifikasi kode game untuk didistribusikan ulang secara komersial, atau menyematkan berkas game (hotlinking) tanpa izin tertulis resmi.",
            "Dilarang memanipulasi skor menggunakan skrip otomatis, injeksi halaman, maupun mengganggu ketersediaan server Teknotama.",
          ],
        },
        {
          title: "3. Ketersediaan Layanan & Tautan Pihak Ketiga",
          paragraphs: [
            "Kami senantiasa menjaga kualitas permainan dan stabilitas server agar dapat diakses 24 jam sehari. Namun, Teknogames disediakan sebagaimana adanya (as-is) tanpa jaminan bebas gangguan teknis pada perangkat atau jaringan lokal pengguna, dan kami dapat memperbarui atau menonaktifkan permainan sewaktu-waktu untuk pemeliharaan.",
            "Portal ini dapat menampilkan iklan Google AdSense maupun tautan menuju situs mitra resmi PT Teknotama Prakarsa Mulia (https://teknotama.com/). Konten dan kebijakan situs eksternal berada di bawah pengelolaan masing-masing penyedia.",
          ],
        },
        {
          title: "4. Perubahan Ketentuan & Kontak Resmi",
          paragraphs: [
            "PT Teknotama Prakarsa Mulia berhak memperbarui Syarat dan Ketentuan ini sesuai kebutuhan operasional dan peraturan perundang-undangan yang berlaku di Indonesia. Pertanyaan hukum atau laporan pelanggaran hak cipta dapat dikirim ke admin@teknotama.com.",
          ],
          links: [
            {
              label: "Buka Halaman Kontak Teknogames",
              href: "/contact",
              external: false,
            },
            {
              label: "Pelajari Kebijakan Privasi",
              href: "/privacy-policy",
              external: false,
            },
          ],
        },
      ],
    },
    contact: {
      kicker: "Dukungan & Korespondensi",
      heading: "Hubungi",
      headingAccent: "Teknogames",
      subtitle:
        "Saluran resmi untuk laporan bug permainan, masukan pengguna, pertanyaan kebijakan privasi, maupun kerja sama pengembangan web bersama PT Teknotama Prakarsa Mulia.",
      updatedAt: "Diperbarui: 8 Desember 2026",
      breadcrumbLabel: "Hubungi Kami",
      contactBoxTitle: "Email Resmi Pengelola Portal & Dukungan Teknis",
      contactBoxDesc:
        "Untuk laporan kendala game HTML5, koreksi konten, permintaan privasi Google AdSense, atau korespondensi kemitraan resmi.",
      sections: [
        {
          title: "Jenis Laporan yang Kami Tangani",
          paragraphs: [
            "Agar pesan Anda segera ditindaklanjuti oleh tim pengembang maupun tim editorial kami, mohon sertakan informasi singkat sesuai topik pertanyaan Anda saat mengirim surel ke admin@teknotama.com.",
          ],
          bullets: [
            "Laporan Bug Game: sebutkan nama game (misalnya Smash Badminton atau Tekno Tetris), jenis perangkat/browser, serta langkah terjadinya kendala.",
            "Masukan & Usulan Game Baru: bagikan ide tema permainan ringan tanpa login yang cocok hadir di koleksi Nusantara kami.",
            "Privasi, Iklan & Hak Cipta: sertakan URL halaman spesifik dan detail permintaan Anda agar segera diproses tim pengelola.",
          ],
        },
        {
          title: "Pengelola Korporat",
          paragraphs: [
            "Teknogames dikelola oleh PT Teknotama Prakarsa Mulia yang beroperasi dari Jakarta, Indonesia. Untuk kebutuhan layanan B2B di bidang infrastruktur jaringan fiber optic, server, sistem awan, keamanan siber, dan pengembangan perangkat lunak perusahaan, kunjungi portal korporat utama kami.",
          ],
          links: [
            {
              label: "Kunjungi Portal Korporat teknotama.com",
              href: "https://teknotama.com/",
              external: true,
            },
            {
              label: "Baca Tentang Teknogames",
              href: "/about",
              external: false,
            },
          ],
        },
      ],
    },
  },
  en: {
    about: {
      kicker: "Official Portal Profile",
      heading: "About",
      headingAccent: "Teknogames",
      subtitle:
        "Free browser-based HTML5 web gaming portal presented by PT Teknotama Prakarsa Mulia for instant desktop and mobile play with zero installation.",
      updatedAt: "Last updated: December 8, 2026",
      breadcrumbLabel: "About Teknogames",
      sections: [
        {
          title: "Our Mission: Lightweight Instant Web Games",
          paragraphs: [
            "Teknogames (teknotama.com/games/) is built by PT Teknotama Prakarsa Mulia as an accessible digital entertainment hub powered by modern web standards (HTML5 Canvas, SVG, and Web Audio API). Our mission is to deliver fast, high-craft casual, sports, puzzle, and arcade games that launch directly inside your browser without app store downloads, mandatory logins, or flagship hardware requirements.",
            "Every game is curated to stay bandwidth-friendly, adapt seamlessly from 360px mobile viewports to widescreen desktop monitors, and provide transparent gameplay rules and mechanics guides.",
          ],
        },
        {
          title: "Original Titles Rooted in Indonesian Culture",
          paragraphs: [
            "Alongside timeless puzzle and sports mechanics, the Teknogames team infuses distinctive Indonesian cultural themes into our games—from weaving through Malioboro streets in a pedicab and stacking temple stone blocks to national stadium penalty shootouts and catching river market fruits in Banjarmasin.",
          ],
          bullets: [
            "100% free to play directly inside Chrome, Safari, Firefox, and Edge browsers.",
            "No paywalls, no forced sign-ups, and zero third-party plugins required.",
            "Synthesized Web Audio effects with a dedicated mute control always within reach.",
            "Personal high scores and favorite lists are stored privately inside your browser's local storage.",
          ],
        },
        {
          title: "Backed by PT Teknotama Prakarsa Mulia",
          paragraphs: [
            "Teknogames operates as an official web property under PT Teknotama Prakarsa Mulia (teknotama.com), an Indonesian technology partner specializing in enterprise IT network infrastructure, cloud engineering, cyber security, and custom software solutions.",
          ],
          links: [
            {
              label: "Browse All Games on Teknogames",
              href: "/",
              external: false,
            },
            {
              label: "Visit PT Teknotama Prakarsa Mulia Website",
              href: "https://teknotama.com/",
              external: true,
            },
            {
              label: "Read Privacy Policy & Ad Cookie Disclosures",
              href: "/privacy-policy",
              external: false,
            },
          ],
        },
      ],
    },
    "privacy-policy": {
      kicker: "Data & Advertising Transparency",
      heading: "Privacy",
      headingAccent: "Policy",
      subtitle:
        "Clear explanation of how Teknogames handles local browser storage, technical access logs, and Google AdSense advertising cookies.",
      updatedAt: "Last updated: December 8, 2026",
      breadcrumbLabel: "Privacy Policy",
      sections: [
        {
          title: "1. Zero-Login Gameplay & Local Browser Storage",
          paragraphs: [
            "All HTML5 games on Teknogames (https://teknotama.com/games/) are playable without creating a user account and without submitting personal identifiers such as names, emails, or passwords for standard play.",
            "Your visual preferences (light or dark theme, Indonesian or English language), favorited game list, and personal high scores are stored locally on your device using browser Web Storage (localStorage) and are not sold or transferred as personal profiles.",
          ],
        },
        {
          title: "2. Third-Party Advertising & Google AdSense Cookies",
          paragraphs: [
            "To keep Teknogames servers running and provide every game completely free of charge, this portal partners with Google AdSense (Publisher ID: ca-pub-2185327779136938).",
            "Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to this website or other websites across the internet. Google's use of advertising cookies enables it and its partners to serve ads to users based on their visit to Teknotama and/or other sites on the internet.",
          ],
          bullets: [
            "You may opt out of personalized advertising at any time by visiting Google Ads Settings.",
            "You may also review Google's advertising technology policy or opt out of third-party vendor cookies via the Digital Advertising Alliance at AboutAds.info.",
            "Blocking or clearing cookies in your browser settings does not prevent you from playing any HTML5 game on Teknogames.",
          ],
          links: [
            {
              label: "Manage Personalized Ads via Google Ads Settings",
              href: "https://www.google.com/settings/ads",
              external: true,
            },
            {
              label: "How Google Uses Advertising Cookies",
              href: "https://policies.google.com/technologies/ads",
              external: true,
            },
            {
              label: "Third-Party Ad Opt-Out (AboutAds.info)",
              href: "https://www.aboutads.info/choices/",
              external: true,
            },
          ],
        },
        {
          title: "3. Technical Server Logs & Security",
          paragraphs: [
            "Like standard web hosting environments, our web server temporarily processes standard request metadata (such as aggregated IP addresses, browser user-agents, timestamps, and referrer paths) strictly for abuse prevention, DDoS mitigation, and service reliability monitoring.",
          ],
        },
        {
          title: "4. User Control & Privacy Inquiries",
          paragraphs: [
            "You can clear local browser storage and cookies at any time through your web browser privacy settings. For questions regarding this Privacy Policy or data handling on Teknogames, please contact our administrative team at admin@teknotama.com.",
          ],
          links: [
            {
              label: "Contact Portal Administration (admin@teknotama.com)",
              href: "/contact",
              external: false,
            },
            {
              label: "View Terms of Service",
              href: "/terms",
              external: false,
            },
          ],
        },
      ],
    },
    terms: {
      kicker: "Service Usage Guidelines",
      heading: "Terms of",
      headingAccent: "Service",
      subtitle:
        "Legal guidelines governing website access, intellectual property of HTML5 games, and service disclaimers for Teknogames.",
      updatedAt: "Last updated: December 8, 2026",
      breadcrumbLabel: "Terms of Service",
      sections: [
        {
          title: "1. Acceptance of Terms",
          paragraphs: [
            "By accessing, browsing, or playing any game on Teknogames (https://teknotama.com/games/), you acknowledge that you have read, understood, and agree to comply with these Terms of Service alongside our Privacy Policy.",
          ],
        },
        {
          title: "2. Personal Non-Commercial License",
          paragraphs: [
            "All HTML5 games, user interface code, visual artwork, synthesized audio, game guides, and editorial articles published on Teknogames are owned by or validly licensed to PT Teknotama Prakarsa Mulia.",
          ],
          bullets: [
            "You are granted free access to play all games on this portal for personal entertainment and educational purposes.",
            "Automated scraping, commercial redistribution, hotlinking game assets, or repackaging source code without written permission is prohibited.",
            "Automated score manipulation, script injection, or interference with Teknotama server operations is strictly prohibited.",
          ],
        },
        {
          title: "3. Service Availability & External Links",
          paragraphs: [
            "We strive to keep all games and infrastructure available continuously, yet the portal is provided on an as-is basis without warranty against client network interruptions. We may update or retire game titles during routine maintenance.",
            "This portal displays advertisements via Google AdSense and links to our corporate parent site PT Teknotama Prakarsa Mulia (https://teknotama.com/). Third-party destinations are governed by their respective terms and policies.",
          ],
        },
        {
          title: "4. Amendments & Legal Contact",
          paragraphs: [
            "PT Teknotama Prakarsa Mulia reserves the right to revise these Terms of Service to reflect operational updates and applicable Indonesian regulations. For legal notices or copyright inquiries, write to admin@teknotama.com.",
          ],
          links: [
            {
              label: "Go to Contact Page",
              href: "/contact",
              external: false,
            },
            {
              label: "Review Privacy Policy",
              href: "/privacy-policy",
              external: false,
            },
          ],
        },
      ],
    },
    contact: {
      kicker: "Support & Inquiries",
      heading: "Contact",
      headingAccent: "Teknogames",
      subtitle:
        "Official channel for game bug reports, player feedback, privacy requests, and enterprise technology inquiries with PT Teknotama Prakarsa Mulia.",
      updatedAt: "Updated: December 8, 2026",
      breadcrumbLabel: "Contact Us",
      contactBoxTitle: "Official Portal Management & Technical Support Email",
      contactBoxDesc:
        "Reach out for HTML5 gameplay bug reports, editorial corrections, Google AdSense privacy inquiries, or formal partnership communication.",
      sections: [
        {
          title: "How We Can Help",
          paragraphs: [
            "To help our engineering and editorial team resolve your request promptly, please include relevant context when emailing admin@teknotama.com.",
          ],
          bullets: [
            "Bug Reports: include the exact game title (such as Smash Badminton or Tekno Tetris), your device/browser version, and steps to reproduce the issue.",
            "New Game Ideas: suggest lightweight instant-play game concepts you would like to see added to Teknogames.",
            "Privacy, Ads & Content Rights: attach the exact page URL and inquiry details so our administration team can respond swiftly.",
          ],
        },
        {
          title: "Corporate Operator",
          paragraphs: [
            "Teknogames is operated by PT Teknotama Prakarsa Mulia in Jakarta, Indonesia. For enterprise B2B IT infrastructure, fiber optic networking, server cloud deployment, cyber security, and custom software inquiries, please visit our main corporate website.",
          ],
          links: [
            {
              label: "Visit Corporate Site teknotama.com",
              href: "https://teknotama.com/",
              external: true,
            },
            {
              label: "Learn About Teknogames",
              href: "/about",
              external: false,
            },
          ],
        },
      ],
    },
  },
};

function getPageIcon(key: TrustPageKey) {
  switch (key) {
    case "about":
      return <Gamepad2 className="w-5 h-5 text-[#d9141d]" />;
    case "privacy-policy":
      return <Cookie className="w-5 h-5 text-[#d9141d]" />;
    case "terms":
      return <Scale className="w-5 h-5 text-[#d9141d]" />;
    case "contact":
      return <Mail className="w-5 h-5 text-[#d9141d]" />;
  }
}

export default function TrustPageView({ pageKey }: { pageKey: TrustPageKey }) {
  const { lang } = useTranslation();
  const [copied, setCopied] = useState(false);

  const locale: "id" | "en" = lang === "en" ? "en" : "id";
  const content = TRUST_CONTENT[locale][pageKey];

  const handleCopyEmail = async () => {
    try {
      await navigator.clipboard.writeText("admin@teknotama.com");
      setCopied(true);
      setTimeout(() => setCopied(false), 2500);
    } catch {
      // Fallback ignored when clipboard API is restricted
    }
  };

  return (
    <div className="space-y-6 pb-8">
      {/* Breadcrumb Navigation */}
      <nav
        aria-label={locale === "en" ? "Breadcrumb" : "Jejak navigasi"}
        className="flex flex-wrap items-center gap-2 text-xs font-medium text-slate-600"
      >
        <Link href="/" className="hover:text-[#d9141d] transition-colors">
          Teknogames
        </Link>
        <ChevronRight className="w-3.5 h-3.5 text-slate-500" />
        <span className="text-slate-900 font-semibold">{content.breadcrumbLabel}</span>
      </nav>

      {/* Hero Header Card */}
      <article className="card-natural p-6 sm:p-8 space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="inline-flex items-center gap-2">
            {getPageIcon(pageKey)}
            <span className="section-kicker">{content.kicker}</span>
          </div>
          <span className="inline-flex items-center gap-1.5 rounded-full border border-[#e5d9d5] px-3 py-1 text-[11px] font-semibold text-slate-400">
            <ShieldCheck className="w-3.5 h-3.5 text-[#d9141d]" />
            <span>{content.updatedAt}</span>
          </span>
        </div>

        <h1 className="section-heading tracking-tight">
          {content.heading} <span>{content.headingAccent}</span>
        </h1>

        <p className="text-sm sm:text-base text-slate-300 leading-relaxed max-w-3xl">
          {content.subtitle}
        </p>

        {/* Cross-navigation pills across all 4 trust pages */}
        <div className="pt-2 flex flex-wrap gap-2">
          {(
            [
              { key: "about", href: "/about", labelId: "Tentang Kami", labelEn: "About Us" },
              {
                key: "privacy-policy",
                href: "/privacy-policy",
                labelId: "Kebijakan Privasi",
                labelEn: "Privacy Policy",
              },
              {
                key: "terms",
                href: "/terms",
                labelId: "Syarat & Ketentuan",
                labelEn: "Terms of Service",
              },
              { key: "contact", href: "/contact", labelId: "Kontak", labelEn: "Contact" },
            ] as const
          ).map((item) => {
            const active = item.key === pageKey;
            return (
              <Link
                key={item.key}
                href={item.href}
                className={`inline-flex items-center min-h-10 px-3.5 py-1.5 rounded-full text-xs font-semibold border transition-colors ${
                  active
                    ? "bg-[#d9141d] border-[#d9141d] text-white"
                    : "border-[#e5d9d5]/60 text-slate-300 hover:border-[#d9141d]"
                }`}
              >
                {locale === "en" ? item.labelEn : item.labelId}
              </Link>
            );
          })}
        </div>
      </article>

      {/* Contact Direct Card (shown prominently on contact page, or compact summary) */}
      {pageKey === "contact" && (
        <div className="card-natural p-6 sm:p-7 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div className="space-y-1">
            <div className="flex items-center gap-2 text-xs font-semibold text-[#d9141d] uppercase tracking-wider">
              <Building2 className="w-4 h-4" />
              <span>PT Teknotama Prakarsa Mulia</span>
            </div>
            <h2 className="text-lg font-bold text-white">{content.contactBoxTitle}</h2>
            <p className="text-xs sm:text-sm text-slate-300">{content.contactBoxDesc}</p>
          </div>

          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <a
              href="mailto:admin@teknotama.com"
              className="btn-primary-clean inline-flex items-center gap-2 min-h-11 px-4 py-2 text-xs sm:text-sm"
            >
              <Mail className="w-4 h-4" />
              <span>admin@teknotama.com</span>
            </a>
            <button
              type="button"
              onClick={handleCopyEmail}
              className="btn-sponsor-clean inline-flex items-center gap-1.5 min-h-11 px-3.5 py-2 text-xs font-semibold cursor-pointer"
            >
              {copied ? <Check className="w-4 h-4 text-emerald-500" /> : <Copy className="w-4 h-4" />}
              <span>{copied ? (locale === "en" ? "Copied" : "Disalin") : locale === "en" ? "Copy" : "Salin"}</span>
            </button>
          </div>
        </div>
      )}

      {/* Main Content Sections */}
      <div className="space-y-4">
        {content.sections.map((section, idx) => (
          <section key={idx} className="card-natural p-6 sm:p-7 space-y-3">
            <h2 className="text-base sm:text-lg font-bold text-white">{section.title}</h2>
            <div className="space-y-2.5 text-sm text-slate-300 leading-relaxed">
              {section.paragraphs.map((p, pIdx) => (
                <p key={pIdx}>{p}</p>
              ))}
            </div>

            {section.bullets && section.bullets.length > 0 && (
              <ul className="list-disc list-inside space-y-1.5 text-sm text-slate-300 leading-relaxed pt-1">
                {section.bullets.map((b, bIdx) => (
                  <li key={bIdx}>{b}</li>
                ))}
              </ul>
            )}

            {section.links && section.links.length > 0 && (
              <div className="pt-2 flex flex-wrap gap-2.5">
                {section.links.map((lnk, lIdx) =>
                  lnk.external ? (
                    <a
                      key={lIdx}
                      href={lnk.href}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1.5 rounded-full border border-[#d9141d]/40 px-3.5 py-1.5 text-xs font-semibold text-[#d9141d] hover:bg-[#d9141d] hover:text-white transition-colors"
                    >
                      <span>{lnk.label}</span>
                      <ExternalLink className="w-3.5 h-3.5" />
                    </a>
                  ) : (
                    <Link
                      key={lIdx}
                      href={lnk.href}
                      className="inline-flex items-center gap-1.5 rounded-full border border-[#d9141d]/40 px-3.5 py-1.5 text-xs font-semibold text-[#d9141d] hover:bg-[#d9141d] hover:text-white transition-colors"
                    >
                      <span>{lnk.label}</span>
                      <ChevronRight className="w-3.5 h-3.5" />
                    </Link>
                  )
                )}
              </div>
            )}
          </section>
        ))}
      </div>
    </div>
  );
}
