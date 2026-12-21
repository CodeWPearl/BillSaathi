import { useTranslations } from "next-intl";
import { setRequestLocale } from "next-intl/server";
import { use } from "react";
import { HealthStatus } from "@/components/health-status";
import { LanguageSwitcher } from "@/components/language-switcher";

// Plain placeholder. Real design starts in S10.
export default function Home({ params }: PageProps<"/[locale]">) {
  const { locale } = use(params);
  setRequestLocale(locale);
  const t = useTranslations("Home");

  return (
    <main className="mx-auto flex max-w-2xl flex-col gap-4 px-6 py-12">
      <LanguageSwitcher />
      <h1 className="text-3xl font-semibold">{t("title")}</h1>
      <p className="text-lg">{t("tagline")}</p>
      <HealthStatus />
      <p className="text-sm opacity-70">{t("placeholderNote")}</p>
    </main>
  );
}
