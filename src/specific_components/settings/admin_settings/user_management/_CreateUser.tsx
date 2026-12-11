import { useEffect, useRef, useState } from "react";
import Fetcher from "../../../../Fetcher/Fetcher";
import type { T_FetchArg } from "../../../../Fetcher/types";
import InputOverlay from "../../../../helpers/InputOverlay";
import CONSTANTS from "../../../../constants/constants";
import type { T_API_Admin_CreateUser_Res } from "../../../../types_api/admin/createUser";
import Input from "../../../../ui_components/Input";
import Password from "../../../../ui_components/Password";
import Toggle from "../../../../ui_components/Toggle";

export default function CreateUser(
  { close, onSuccess }:
  { close: () => void, onSuccess: () => void }
) {
  const [fetchData, setFetchData] = useState<T_FetchArg<T_API_Admin_CreateUser_Res>>({ state: "Not fetched yet", data: null });
  const formRef = useRef<HTMLFormElement>(null);

  const [usernameValid, setUsernameValid] = useState<boolean>(false);
  const [passwordValid, setPasswordValid] = useState<boolean>(false);

  useEffect(() => {
    if (fetchData.state === "Fetched successfully!" && fetchData.data.success)
      onSuccess();
  }, [fetchData.state]);

  return (
    <>
      <Fetcher url={ `${CONSTANTS.BASE_URL}/api/admin/create_user` } method="POST" setState={ setFetchData } state={ fetchData.state } form={ formRef.current } />

      <InputOverlay
        close={ close }
        fetching={ fetchData.state === "Fetching..."}
        startFetching={ () => setFetchData({ state: "Fetching...", data: null }) }
        title={ "Create user" }
        formRef={ formRef }
        errMsg={ fetchData.data === null? null : fetchData.data.errMsg }
        disableSubmit={ !(usernameValid && passwordValid) }
        submitText="Create"

        child={<>
          <label htmlFor="username" className="font-semibold">Username</label>
          <Input
            name="username"
            id="username"

            invalid={ !usernameValid }
            reportValid={ () => setUsernameValid(true) }
            reportInvalid={ () => setUsernameValid(false) }

            validChars={ CONSTANTS.USER_INPUT.USERNAME.USERNAME_VALID_CHARS}
            validCharsHumanReadable={ CONSTANTS.USER_INPUT.USERNAME.USERNAME_VALID_CHARS_HUMAN_READABLE }
            minLength={ CONSTANTS.USER_INPUT.USERNAME.MIN_LEN }
            maxLength={ CONSTANTS.USER_INPUT.USERNAME.MAX_LEN }
          />

          <label htmlFor="password" className="font-semibold pt-4">New password</label>
          <Password
            name="password"
            id="password"

            invalid={ !passwordValid }
            reportValid={ () => setPasswordValid(true) }
            reportInvalid={ () => setPasswordValid(false) }

            minLength={ CONSTANTS.USER_INPUT.PASSWORD.MIN_LEN }
            maxLength={ CONSTANTS.USER_INPUT.PASSWORD.MAX_LEN }
          />

          <Toggle name="isAdmin" id="isAdmin" labelText="Admin" checked={ false }/>
        </>}
      />
    </>
  );
}