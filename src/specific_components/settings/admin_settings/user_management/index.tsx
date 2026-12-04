import { type JSX, useState } from "react";
import type { T_FetchArg } from "../../../../Fetcher/types";
import FetchStateDisplayLarge from "../../../../Fetcher/FetchStateDisplayLarge";
import Fetcher from "../../../../Fetcher/Fetcher";
import type { T_GetUsersResponse } from "../../../../types_api/admin/getUsers";
import EditImg from "./_EditImg";
import LogoutImg from "./_LogoutImg";
import DeleteImg from "./_DeleteImg";
import EditUser from "./_EditUser";

export default function UserManagement() {
  const [getUsersData, setGetUsersData] = useState<T_FetchArg<T_GetUsersResponse>>({ state: "Fetching...", data: null});
  const [curAction, setCurAction] = useState<JSX.Element | null>(null);

  if (getUsersData.state !== "Fetched successfully!")return (
    <div>
      <Fetcher form={ null } method="GET" setState={ setGetUsersData } state={ getUsersData.state } url="http://localhost:5000/api/admin/get_users" />
      <FetchStateDisplayLarge fetchState={ getUsersData.state } />
    </div>
  );

  return (<>
    <div className="grid grid-cols-5 text-center">
      <div>Username</div>
      <div>Admin</div>
      <div>Edit</div>
      <div>Logout</div>
      <div>Delete</div>

      { getUsersData.data.users.map((data, index) =>
        <>
          <div key={`${index}-username`}>{ data.name }</div>
          <div key={`${index}-admin`}>{ data.admin? "Admin" : "" }</div>

          <button key={`${index}-edit`} onClick={ () => setCurAction(
            <EditUser
              admin={ data.admin }
              close={ () => setCurAction(null) }
              username={ data.name }
              mayNotModifyAdmin={ false } // TODO
            />
          )}><EditImg /></button>

          <button key={`${index}-logout`}><LogoutImg /></button>

          { getUsersData.data.curUser === data.name? <div></div> :
            <button key={`${index}-delete`}><DeleteImg /></button>
          }
        </>
      ) }

      {/* <InputOverlay child={ <div>X</div> } /> */}
    </div>

    { curAction }
  </>);
}