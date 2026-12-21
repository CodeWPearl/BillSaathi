import type { Metadata } from "next";
import { Noto_Sans, Noto_Sans_Bengali, Noto_Sans_Devanagari } from "next/font/google";
import { notFound } from "next/navigation";
import { hasLocale, NextIntlClientProvider } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { Providers } from "@/components/providers";
import { routing } from "@/i18n/routing";
import "../globals.css";

// Placeholder fonts with full Bengali and Devanagari coverage. The final
// type choices are made in S10 (design system).
const latin = Noto_Sans({ subsets: ["latin"], variable: "--font-latin" });
const bengali = Noto_Sans_Bengali({ subsets: ["bengali"], variable: "--font-bengali" });
const devanagari = Noto_Sans_Devanagari({ subsets: ["devanagari"], variable: "--font-devanagari" });

export function generateStaticParams() {
  return routing.locales.map((locale) => ({ locale }));
}

export async function generateMetadata({ params }: LayoutProps<"/[locale]">): Promise<Metadata> {
  const { locale } = await params;
  if (!hasLocale(routing.locales, locale)) return {};
  const t = await getTranslations({ locale, namespace: "Meta" });
  return { title: t("title"), description: t("description") };
}

export default async function LocaleLayout({ children, params }: LayoutProps<"/[locale]">) {
  const { locale } = await params;
  if (!hasLocale(routing.locales, locale)) notFound();
  setRequestLocale(locale);
  const t = await getTranslations({ locale, namespace: "Footer" });

  return (
    <html
      lang={locale}
      className={`${latin.variable} ${bengali.variable} ${devanagari.variable} h-full antialiased`}
    >
      <body className="flex min-h-full flex-col font-sans">
        <NextIntlClientProvider>
          <Providers>
            <div className="flex-1">{children}</div>
            <footer className="border-t px-6 py-4 text-sm opacity-80">{t("disclaimer")}</footer>
          </Providers>
        </NextIntlClientProvider>
      </body>
    </html>
  );
}
