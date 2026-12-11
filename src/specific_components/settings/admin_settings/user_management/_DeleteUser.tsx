import { useEffect, useRef, useState } from "react";
import Fetcher from "../../../../Fetcher/Fetcher";
import type { T_FetchArg } from "../../../../Fetcher/types";
import InputOverlay from "../../../../helpers/InputOverlay";
import CONSTANTS from "../../../../constants/constants";
import type { T_API_Admin_CreateUser_Res } from "../../../../types_api/admin/createUser";

export default function DeleteUser(
  { close, onSuccess, username }:
  { close: () => void, onSuccess: () => void, username: string }
) {
  const [fetchData, setFetchData] = useState<T_FetchArg<T_API_Admin_CreateUser_Res>>({ state: "Not fetched yet", data: null });
  const formRef = useRef<HTMLFormElement>(null);

  useEffect(() => {
    if (fetchData.state === "Fetched successfully!" && fetchData.data.success)
      onSuccess();
  }, [fetchData.state])

  return (
    <>
      <Fetcher url={ `${CONSTANTS.BASE_URL}/api/admin/delete_user` } method="POST" setState={ setFetchData } state={ fetchData.state } form={ formRef.current } />

      <InputOverlay
        close={ close }
        fetching={ fetchData.state === "Fetching..."}
        startFetching={ () => setFetchData({ state: "Fetching...", data: null }) }
        title={ `Delete user <${username}>` }
        formRef={ formRef }
        errMsg={ fetchData.data === null? null : fetchData.data.errMsg }
        disableSubmit={ false }
        submitText="Delete"

        child={<>
          <input name="username" hidden defaultValue={ username } />
        </>}
      />
    </>
  );
}