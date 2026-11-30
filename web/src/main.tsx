import { createRoot } from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import "./index.css";
import App from "./App";
import { SystemActionsProvider } from "./contexts/SystemActions";
import { I18nProvider } from "./i18n";
import { exposePluginSDK } from "./plugins";
import { ThemeProvider } from "./themes";
import { CHIPER_BASE_PATH } from "./lib/api";
import { startNeonRandomiser } from "./lib/neon-random";

// Expose the plugin SDK before rendering so plugins loaded via <script>
// can access React, components, etc. immediately.
exposePluginSDK();

// Seed the NEON VOID running lights. Runs before the first paint so no box
// appears synchronised for a frame, and keeps watching for the lazy
// panels/dialogs/tables the dashboard mounts on route changes.
startNeonRandomiser();

createRoot(document.getElementById("root")!).render(
  <BrowserRouter basename={CHIPER_BASE_PATH || undefined}>
    <I18nProvider>
      <ThemeProvider>
        <SystemActionsProvider>
          <App />
        </SystemActionsProvider>
      </ThemeProvider>
    </I18nProvider>
  </BrowserRouter>,
);
