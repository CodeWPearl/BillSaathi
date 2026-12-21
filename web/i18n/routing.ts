import { defineRouting } from "next-intl/routing";

export const locales = ["bn", "hi", "en"] as const;
export type Locale = (typeof locales)[number];

export const routing = defineRouting({
  locales,
  // Consumer pages default to Bengali. Staff pages (S12) link to /en/... by default.
  defaultLocale: "bn",
  // Always show the locale in the URL (/bn, /hi, /en) so every page can be
  // rendered statically per language.
  localePrefix: "always",
  // Do not guess from the browser; Kolkata users get Bengali unless they switch.
  localeDetection: false,
});
