import Login from "./auth_pages/Login";
import type CookieManager from "./helpers/CookieManager";

export default function App(
  { cookieManager }:
  { cookieManager: CookieManager }
) {
  const urlSearchParams = new URLSearchParams(window.location.search);

  if (urlSearchParams.get("login") === "required") return <Login cookieManager={ cookieManager } />;

  return (
    <>
      TEST
    </>
  )
}
