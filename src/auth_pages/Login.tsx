import { useEffect, useRef, useState } from "react";
import Fetcher from "../Fetcher/Fetcher";
import type { T_FetchArg } from "../Fetcher/types";
import type CookieManager from "../helpers/CookieManager";
import CONSTANTS from "../constants/constants";
import type { T_API_Login_Res } from "../types_api/general/login";
import Input from "../ui_components/Input";
import Password from "../ui_components/Password";
import SubmitButton from "../ui_components/SubmitButton";
import ErrorText from "../ui_components/ErrorText";
import DisplayUser from "./_DisplayUser";

export default function Login(
  { cookieManager, loginFinished }:
  { cookieManager: CookieManager, loginFinished: () => void }
) {
  const formRef = useRef<HTMLFormElement>(null);
  const [fetchData, setFetchData] = useState<T_FetchArg<T_API_Login_Res>>({ state: "Not fetched yet", data: null });

  useEffect(() => {
    if (fetchData.state === "Fetched successfully!" && fetchData.data.success) {
      cookieManager.saveCurCookie();
      loginFinished();
    }
  }, [fetchData]);

  return (
    <div className="flex w-screen h-screen justify-center">
      <div className="flex flex-col gap-8 h-3/5">
        <div className="flex grow"></div>

        <form ref={ formRef } className="flex flex-col items-center justify-center gap-2">

          <Fetcher method="POST" setState={ setFetchData } state={ fetchData.state } url={ `${CONSTANTS.BASE_URL}/api/login` } form={ formRef.current } />
          
          <label htmlFor="username">Username</label>
          <Input
            readOnly={ fetchData.state === "Fetching..." }
            name="username"
            id="username"
          />

          <label htmlFor="password">Password</label>
          <Password
            readOnly={ fetchData.state === "Fetching..." }
            name="password"
            id="password"
          />

          { fetchData.state === "Fetched successfully!" && !fetchData.data.success? <ErrorText text={ fetchData.data.errMsg } /> : <></> }

          <SubmitButton
            fetching={ fetchData.state === "Fetching..." }
            text="Login"
            onClick={ (e) => { e.preventDefault(); setFetchData({ state: "Fetching...", data: null }); } }
          />

        </form>

        <div className="flex flex-col gap-4">
          { cookieManager.getAvailableUsers().map((value, index) =>
            // <div className="bg-gray-400 rounded-lg flex flex-row px-2" key={ index }>
            //   <button className="flex grow text-center" onClick={ () => {
            //     cookieManager.applyCookie(value[0], value[1]);
            //     loginFinished();
            //   } }>
            //     <div>{ value[0] }</div>
            //   </button>
            //   <button><LogoutIcon /></button>
            // </div>

            <DisplayUser
              key={ index }
              username={ value[0] }
              token={ value[1] }
              cookieManager={ cookieManager }
            />
          )}
        </div>

      </div>
    </div>
  );
}