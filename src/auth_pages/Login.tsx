import { useRef, useState } from "react";
import Fetcher from "../Fetcher/Fetcher";
import type { T_FetchArg } from "../Fetcher/types";
import type CookieManager from "../helpers/CookieManager";
import CONSTANTS from "../constants/constants";
import type { T_LoginResponse } from "../types_api/general/login";

export default function Login(
  { cookieManager, loginFinished }:
  { cookieManager: CookieManager, loginFinished: () => void }
) {
  const formRef = useRef<HTMLFormElement>(null);
  const [fetchData, setFetchData] = useState<T_FetchArg<T_LoginResponse>>({ state: "Not fetched yet", data: null });

  if (fetchData.state === "Fetched successfully!" && fetchData.data.success) {
    // cookieManager.saveCurCookie();
    loginFinished();
    return <></>;
  }

  return (
    <div>
      <form ref={ formRef }>
        
        <label htmlFor="username">Username</label>
        <input readOnly={ fetchData.state === "Fetching..." } name="username" id="username" type="text" />

        <label htmlFor="password">Password</label>
        <input readOnly={ fetchData.state === "Fetching..." } name="password" id="password" type="password" />

        <Fetcher method="POST" setState={ setFetchData } state={ fetchData.state } url={ `${CONSTANTS.BASE_URL}/api/login` } form={ formRef.current } />

        { fetchData.state === "Fetching..."? <>...</> :
          <button
            type="submit"
            onClick={ (e) => { e.preventDefault(); setFetchData({ state: "Fetching...", data: null }); } }
          >SUBMIT</button>
        }

      </form>
    </div>
  );
}