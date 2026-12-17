import { useEffect, useRef, useState } from "react";
import type { T_FetchArg } from "../Fetcher/types";
import type { T_API_TokenValid_Res } from "../types_api/general/token_valid";
import Fetcher from "../Fetcher/Fetcher";
import CONSTANTS from "../constants/constants";
import FetchStateDisplaySmall from "../Fetcher/FetchStateDisplaySmall";
import LogoutIcon from "../icons/Logout";
import type { T_API_LogoutFetch_Res } from "../types_api/general/logout_fetch";
import type CookieManager from "../helpers/CookieManager";

export default function DisplayUser(
  { username, token, cookieManager }:
  { username: string, token: string, cookieManager: CookieManager }
) {
  const [isValidData, setIsValidData] = useState<T_FetchArg<T_API_TokenValid_Res>>({ "state": "Not fetched yet", "data": null });
  const [removeData, setRemoveData] = useState<T_FetchArg<T_API_LogoutFetch_Res>>({ "state": "Not fetched yet" , "data": null });
  const formRef = useRef<HTMLFormElement>(null);
  const [removed, setRemoved] = useState<boolean>(false);

  useEffect(() => {
    setIsValidData({ "state": "Fetching...", "data": null });
  }, []);

  useEffect(() => {
    if (removeData.state === "Fetched successfully!") {
      cookieManager.remove_data(username, token);
      setRemoved(true);
    }
  }, [removeData]);
  
  useEffect(() => {
    if (isValidData.state === "Fetched successfully!" && !isValidData.data.valid) {
      setTimeout(() => {
        cookieManager.remove_data(username, token);
        setRemoved(true);
      }, 2000);
    }
  }, [isValidData]);

  if (removed) return (<></>);

  return (
    <div className="flex flex-row bg-gray-500 rounded-lg pl-2">
      <form ref={ formRef } hidden>
        <input name="username" defaultValue={ username } />
        <input name="token" defaultValue={ token } />
      </form>

      <Fetcher
        form={ formRef.current }
        method="POST"
        setState={ setIsValidData }
        state={ isValidData.state }
        url={ `${CONSTANTS.BASE_URL}/api/token_valid` }
      />

      <Fetcher
        form={ formRef.current }
        method="POST"
        setState={ setRemoveData }
        state={ removeData.state }
        url={ `${CONSTANTS.BASE_URL}/api/logout_fetch` }
      />

      { isValidData.state !== "Fetched successfully!"? 
        <FetchStateDisplaySmall fetchState={ isValidData.state } /> :
        <>
          <div className={ `flex grow text-center ${isValidData.data.valid? "" : "line-through"}` }>{ username }</div>

          { isValidData.data.valid && removeData.state !== "Fetching..." ?
            <button onClick={ () => setRemoveData({ "state": "Fetching...", "data": null }) }><LogoutIcon /></button>
          : <></> }

          { removeData.state === "Fetching..."? <FetchStateDisplaySmall fetchState={ removeData.state } /> : <></> }
        </>
      }
    </div>
  );
}