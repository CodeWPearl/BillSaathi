// Fails (exit code 1) if any translation key exists in one locale file but
// not in the others, or if a value is empty. Run with: pnpm test:i18n
import { readFileSync, readdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const messagesDir = join(dirname(fileURLToPath(import.meta.url)), "..", "messages");
const LOCALES = ["bn", "hi", "en"];

/** Flatten {"a": {"b": "x"}} into Map{"a.b" => "x"}. */
function flatten(obj, prefix = "", out = new Map()) {
  for (const [key, value] of Object.entries(obj)) {
    const path = prefix ? `${prefix}.${key}` : key;
    if (value !== null && typeof value === "object") flatten(value, path, out);
    else out.set(path, value);
  }
  return out;
}

const files = readdirSync(messagesDir).filter((f) => f.endsWith(".json"));
const errors = [];

for (const locale of LOCALES) {
  if (!files.includes(`${locale}.json`)) errors.push(`missing file messages/${locale}.json`);
}

const flat = Object.fromEntries(
  LOCALES.filter((l) => files.includes(`${l}.json`)).map((l) => [
    l,
    flatten(JSON.parse(readFileSync(join(messagesDir, `${l}.json`), "utf8"))),
  ]),
);

const allKeys = new Set(Object.values(flat).flatMap((m) => [...m.keys()]));
for (const key of [...allKeys].sort()) {
  for (const [locale, map] of Object.entries(flat)) {
    if (!map.has(key)) errors.push(`${locale}.json is missing "${key}"`);
    else if (typeof map.get(key) !== "string" || map.get(key).trim() === "")
      errors.push(`${locale}.json has an empty value for "${key}"`);
  }
}

if (errors.length) {
  console.error(`i18n check failed with ${errors.length} problem(s):`);
  for (const e of errors) console.error(`  - ${e}`);
  process.exit(1);
}
console.log(`i18n check passed: ${allKeys.size} keys in ${LOCALES.join(", ")}.`);
