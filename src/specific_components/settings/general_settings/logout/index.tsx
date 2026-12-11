import { useEffect, useState, type JSX } from "react";
import InputOverlay from "../../../../helpers/InputOverlay";
import type { T_FetchArg } from "../../../../Fetcher/types";
import type { T_API_LogoutSelf_Res } from "../../../../types_api/general/logout_self";
import type { T_API_LogoutAllSelf_Res } from "../../../../types_api/general/logout_all_self";
import Fetcher from "../../../../Fetcher/Fetcher";
import ErrorText from "../../../../ui_components/ErrorText";
import CONSTANTS from "../../../../constants/constants";

type T_overlayToShow = "neither" | "logoutCurrent" | "logoutAll";

export default function Logout(
  { logout }:
  { logout: () => void }
) {
  const [overlayToShow, setOverlayToShow] = useState<T_overlayToShow>("neither");

  const [logoutLocal, setLogoutLocal] = useState<T_FetchArg<T_API_LogoutSelf_Res>>({ state: "Not fetched yet", data: null});
  const [logoutAll, setLogoutAll] = useState<T_FetchArg<T_API_LogoutAllSelf_Res>>({ state: "Not fetched yet", data: null});

  useEffect(() => {
    if (
      (logoutLocal.state === "Fetched successfully!" && logoutLocal.data?.success) ||
      (logoutAll.state === "Fetched successfully!" && logoutAll.data?.success)
    )
      logout();
  }, [logoutLocal, logoutAll, logout]);

  return (
    <div className="flex flex-col">

      {/* logout current session */}

      <Fetcher form={ null } method="GET" setState={ setLogoutLocal } state={ logoutLocal.state } url={ `${CONSTANTS.BASE_URL}/api/logout` } />

      { overlayToShow === "logoutCurrent"? 
        <InputOverlay
          close={ () => setOverlayToShow("neither") }
          fetching={ logoutLocal.state === "Fetching..."}
          startFetching={ () => setLogoutLocal({ state: "Fetching...", data: null }) }
          title={ "Logout from this session" }
          formRef={ null }
          errMsg={ logoutLocal.data === null? null : logoutLocal.data.errMsg }
          disableSubmit={ false }
          submitText="Logout"
          child={ logoutLocal.data !== null && logoutLocal.data.errMsg !== null ? <ErrorText text={ logoutLocal.data.errMsg } /> : <></> }
        />
      : <></> }

      <button onClick={ () => setOverlayToShow("logoutCurrent") }>Logout from this session</button>

      {/* logout all */}

      <Fetcher form={ null } method="GET" setState={ setLogoutAll } state={ logoutAll.state } url={ `${CONSTANTS.BASE_URL}/api/logout_all` } />

      { overlayToShow === "logoutAll"? 
        <InputOverlay
          close={ () => setOverlayToShow("neither") }
          fetching={ logoutAll.state === "Fetching..."}
          startFetching={ () => setLogoutAll({ state: "Fetching...", data: null }) }
          title={ "Logout from all sessions" }
          formRef={ null }
          errMsg={ logoutAll.data === null? null : logoutAll.data.errMsg }
          disableSubmit={ false }
          submitText="Logout all"
          child={ logoutAll.data !== null && logoutAll.data.errMsg !== null ? <ErrorText text={ logoutAll.data.errMsg } /> : <></> }
        />
      : <></> }

      <button onClick={ () => setOverlayToShow("logoutAll") }>Logout from all sessions</button>

    </div>
  )
}