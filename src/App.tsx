import { useState } from "react";
import Login from "./auth_pages/Login";
import type CookieManager from "./helpers/CookieManager";
import MainNavBar from "./specific_components/MainNavBar";
import Settings from "./specific_components/settings";
import removeSearchParam from "./helpers/removeSearchParam";

type T_AppState = "Login" | "Settings" | "Mail";

export default function App(
  { cookieManager }:
  { cookieManager: CookieManager }
) {
  const [appState, setAppState] = useState<T_AppState>("Mail");
  const [curUser, setCurUser] = useState<string | null>(cookieManager.getCurUser());

  // if (new URLSearchParams(window.location.search).get("login") === "required") {
  //   // if (appState !== "Login") setAppState("Login");
  //   return <Login cookieManager={ cookieManager } loginFinished={ () => { removeSearchParam("login"); setAppState("Mail"); } } />
  // }

  if (curUser === null) {
    // if (appState !== "Login") setAppState("Login");
    return <Login cookieManager={ cookieManager } loginFinished={ () => { setCurUser(cookieManager.getCurUser()); setAppState("Mail"); } } />
  }

  return (
    <>
      <MainNavBar
        goToSettings={ () => {setAppState("Settings")} }
      />

      { appState === "Settings"? <Settings curUser={ curUser } logout={ () => setCurUser(null) }/> : <></> }
    </>
  )
}
