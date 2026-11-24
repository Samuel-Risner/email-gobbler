import { useRef, useState } from "react";
import Fetcher from "../Fetcher/Fetcher";
import type { T_FetchStates } from "../Fetcher/types";
import type CookieManager from "../helpers/CookieManager";

export default function Login(
  { cookieManager }:
  { cookieManager: CookieManager }
) {
  const formRef = useRef<HTMLFormElement>(null);
  const [fetchState, setFetchState] = useState<T_FetchStates>("Not fetched yet");

  if (fetchState === "Fetched successfully!") cookieManager.saveCurCookie();

  return (
    <div>
      <form ref={ formRef }>
        
        <label htmlFor="username">Username</label>
        <input disabled={fetchState === "Fetching..."} name="username" id="username" type="text" />

        <label htmlFor="password">Password</label>
        <input disabled={fetchState === "Fetching..."} name="password" id="password" type="password" />

        <Fetcher method="POST" setState={ setFetchState } state={ fetchState } url="/login" form={ formRef.current } />

        <button
          disabled={fetchState === "Fetching..."}
          type="submit"
          onClick={ (e) => { e.preventDefault(); setFetchState("Fetching..."); } }
        >SUBMIT</button>

      </form>
    </div>
  );
}