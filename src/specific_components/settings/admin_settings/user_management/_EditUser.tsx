import { useEffect, useRef, useState } from "react";
import InputOverlay from "../../../../helpers/InputOverlay";
import type { T_FetchArg } from "../../../../Fetcher/types";
import type { T_API_Admin_EditUser_Res } from "../../../../types_api/admin/editUser";
import Input from "../../../../ui_components/Input";
import Password from "../../../../ui_components/Password";
import Toggle from "../../../../ui_components/Toggle";
import Fetcher from "../../../../Fetcher/Fetcher";
import CONSTANTS from "../../../../constants/constants";

export default function EditUser(
  { username, admin, close, mayModifyAdmin, onSuccess }:
  { username: string, admin: boolean, close: () => void, mayModifyAdmin: boolean, onSuccess: () => void }
) {
  const [fetchData, setFetchData] = useState<T_FetchArg<T_API_Admin_EditUser_Res>>({ state: "Not fetched yet", data: null });
  const formRef = useRef<HTMLFormElement>(null);

  useEffect(() => {
    if (fetchData.state === "Fetched successfully!" && fetchData.data.success)
      onSuccess();
  }, [fetchData.state]);

  return (
    <>
      <Fetcher url={ `${CONSTANTS.BASE_URL}/api/admin/edit_user` } method="POST" setState={ setFetchData } state={ fetchData.state } form={ formRef.current } />

      <InputOverlay
        close={ close }
        fetching={ fetchData.state === "Fetching..."}
        startFetching={ () => setFetchData({ state: "Fetching...", data: null }) }
        title={ `Edit user <${username}>`}
        formRef={ formRef }
        errMsg={ fetchData.data === null? null : fetchData.data.errMsg }
        disableSubmit={ false }
        submitText="Apply"

        child={<>
          <label htmlFor="newUsername">New username</label>
          <Input name="newUsername" id="newUsername" defaultValue={ username } />

          <label htmlFor="newPassword">New password</label>
          <Password name="newPassword" id="newPassword" />

          { mayModifyAdmin? <></> :
            <Toggle name="makeAdmin" id="makeAdmin" labelText="Admin" checked={ admin } />
          }

          <input name="oldUsername" hidden defaultValue={ username } />
        </>}
      />
    </>
  );
}