import { useEffect, useRef, useState } from "react";
import type { T_FetchArg } from "../Fetcher/types";
import type { T_API_TokenValid_Res } from "../types_api/general/token_valid";
import Fetcher from "../Fetcher/Fetcher";
import CONSTANTS from "../constants/constants";
import FetchStateDisplaySmall from "../Fetcher/FetchStateDisplaySmall";
import LogoutIcon from "../icons/Logout";

export default function DisplayUser(
  { username, token }:
  { username: string, token: string }
) {
  const [isValidData, setIsValidData] = useState<T_FetchArg<T_API_TokenValid_Res>>({ "state": "Not fetched yet", "data": null });
  // const [removeData, setRemoveData] = useState<T_;
  const formRef = useRef<HTMLFormElement>(null);

  console.log(isValidData);

  useEffect(() => {
    setIsValidData({ "state": "Fetching...", "data": null });
  }, []);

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

      { isValidData.state !== "Fetched successfully!"? 
        <FetchStateDisplaySmall fetchState={ isValidData.state } /> :
        <>
          <div className={ `flex grow text-center ${isValidData.data.valid? "" : "line-through"}` }>{ username }</div>
          { isValidData.data.valid? <button><LogoutIcon /></button> : <></>}
        </>
      }
    </div>
  );
}