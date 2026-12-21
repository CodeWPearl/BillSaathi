import createMiddleware from "next-intl/middleware";
import { routing } from "./i18n/routing";

// Adds the locale prefix to URLs (e.g. / -> /bn) and remembers the user's choice.
export default createMiddleware(routing);

export const config = {
  // Skip the API proxy, Next.js internals and files with an extension.
  matcher: ["/((?!api|_next|_vercel|.*\\..*).*)"],
};
