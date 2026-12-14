import { useState } from "react";
import Login from "./auth_pages/Login";
import type CookieManager from "./helpers/CookieManager";
import MainNavBar from "./specific_components/MainNavBar";
import Settings from "./specific_components/settings";

type T_AppState = "Settings" | "Mail";

export default function App(
  { cookieManager }:
  { cookieManager: CookieManager }
) {
  const [appState, setAppState] = useState<T_AppState>("Mail");
  const [curUser, setCurUser] = useState<string | null>(cookieManager.getCurUser());

  if (curUser === null)
    return <Login cookieManager={ cookieManager } loginFinished={ () => { setCurUser(cookieManager.getCurUser()); setAppState("Mail"); } } />

  return (
    <>
      <MainNavBar
        goToSettings={ () => setAppState("Settings") }
      />

      { appState === "Settings"? <Settings
        curUser={ curUser }
        logout={ () => setCurUser(null) }
        goToSwitch={ () => setCurUser(null) }
      /> : <></> }
    </>
  )
}
