import { StrictMode } from "react";
import { createRoot } from "react-dom/client";

import App from "./App.tsx";
import CookieManager from "./helpers/CookieManager.ts";

import "./index.css";

const cookieManager = new CookieManager();

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App
      cookieManager={ cookieManager }
    />
  </StrictMode>
);
