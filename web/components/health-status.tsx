"use client";

import { useQuery } from "@tanstack/react-query";
import { useTranslations } from "next-intl";
import { api } from "@/lib/api";

export function HealthStatus() {
  const t = useTranslations("Health");
  const { data, isPending, isError } = useQuery({
    queryKey: ["health"],
    queryFn: ({ signal }) => api.health({ signal }),
  });

  let text: string;
  if (isPending) text = t("loading");
  else if (isError) text = t("error");
  else text = t("ok", { version: data.version });

  return (
    <p role="status" aria-live="polite" data-testid="health-status">
      <span className="font-medium">{t("label")}:</span> {text}
    </p>
  );
}
