import { useState } from "react";
import type { T_FetchArg } from "../../../../Fetcher/types";
import FetchStateDisplayLarge from "../../../../Fetcher/FetchStateDisplayLarge";
import Fetcher from "../../../../Fetcher/Fetcher";
import type { T_API_Admin_GetUsers_Res } from "../../../../types_api/admin/getUsers";
import EditIcon from "../../../../icons/Edit";
import LogoutIcon from "../../../../icons/Logout";
import DeleteIcon from "../../../../icons/Delete";
import EditUser from "./_EditUser";
import CreateUser from "./_CreateUser";
import LogoutAll from "./_LogoutAll";
import DeleteUser from "./_DeleteUser";
import CONSTANTS from "../../../../constants/constants";

type T_overlayToShow = "none" | "add" | "edit" | "logout" | "delete";

export default function UserManagement(
  { curUser }:
  { curUser: string }
) {
  const [getUsersData, setGetUsersData] = useState<T_FetchArg<T_API_Admin_GetUsers_Res>>({ state: "Fetching...", data: null});
  const [curOverlayToShow, setCurOverlayToShow] = useState<T_overlayToShow>("none");
  const [showOverlayFor, setShowOverlayFor] = useState<string | null>(null);

  if (getUsersData.state !== "Fetched successfully!") return (
    <div>
      <Fetcher form={ null } method="GET" setState={ setGetUsersData } state={ getUsersData.state } url={ `${CONSTANTS.BASE_URL}/api/admin/get_users` } />
      <FetchStateDisplayLarge fetchState={ getUsersData.state } />
    </div>
  );

  return (<>
    {/* add user */}

    { curOverlayToShow === "add"?
      <CreateUser 
        close={ () => setCurOverlayToShow("none") }
        onSuccess={ () => { setCurOverlayToShow("none"); setGetUsersData({ state: "Fetching...", data: null }); } }
      />
    : <></> }

    <div>
      <button onClick={ () => setCurOverlayToShow("add") }>Add User</button>
    </div>

    <div className="grid grid-cols-9 text-center">
      <div className="font-bold border-b-2">Username</div>
      <div className="font-bold border-b-2">Admin</div>
      <div className="font-bold border-b-2">Edit</div>
      <div className="font-bold border-b-2">Sessions</div>
      <div className="font-bold border-b-2">Logout</div>
      <div className="font-bold border-b-2">Delete</div>

      { getUsersData.data.users.map((data, index) => <>
        {/* edit user overlay */}

        { curOverlayToShow === "edit" && showOverlayFor === data.name?
          <EditUser
          key={`${index}-overlayEdit`}
            admin={ data.admin }
            close={ () => setCurOverlayToShow("none") }
            username={ data.name }
            mayModifyAdmin={ curUser === data.name }
            onSuccess={ () => { setCurOverlayToShow("none"); setGetUsersData({ "state": "Fetching...", "data": null}); } }
          />
        : <div></div> }

        {/* logout user overlay */}

        { curOverlayToShow === "logout" && showOverlayFor === data.name?
          <LogoutAll
            key={`${index}-overlayLogout`}
            close={ () => setCurOverlayToShow("none") }
            onSuccess={ () => { setCurOverlayToShow("none"); setGetUsersData({ "state": "Fetching...", "data": null}); } }
            username={ data.name }
          />
        : <div></div> }

        {/* delete user overlay */}

        { curOverlayToShow === "delete" && showOverlayFor === data.name?
          <DeleteUser
            key={`${index}-overlayDelete`}
            close={ () => setCurOverlayToShow("none") }
            onSuccess={ () => { setCurOverlayToShow("none"); setGetUsersData({ "state": "Fetching...", "data": null}); } }
            username={ data.name }
          />
        : <div></div> }

          <div key={`${index}-username`}>{ curUser === data.name? `[${data.name}]` : data.name }</div>
          <div key={`${index}-admin`}>{ data.admin? "Admin" : "" }</div>

          <button key={`${index}-edit`} className="m-auto" onClick={ () => { setCurOverlayToShow("edit"); setShowOverlayFor(data.name); } }><EditIcon /></button>

          <div key={`${index}-sessionCount`}>{ data.sessionsCount }</div>

          { data.sessionsCount === 0 || curUser === data.name? <div key={`${index}-logout`}></div> :
            <button key={`${index}-logout`} className="m-auto" onClick={ () => { setCurOverlayToShow("logout"); setShowOverlayFor(data.name); } }><LogoutIcon /></button>
          }

          { curUser === data.name? <div key={`${index}-no-delete`}></div> :
            <button key={`${index}-delete`} className="m-auto" onClick={ () => { setCurOverlayToShow("delete"); setShowOverlayFor(data.name); } }><DeleteIcon /></button>
          }
        </>
      ) }

    </div>
  </>);
}