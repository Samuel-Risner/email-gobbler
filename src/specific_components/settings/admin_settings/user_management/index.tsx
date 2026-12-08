import { type JSX, useState } from "react";
import type { T_FetchArg } from "../../../../Fetcher/types";
import FetchStateDisplayLarge from "../../../../Fetcher/FetchStateDisplayLarge";
import Fetcher from "../../../../Fetcher/Fetcher";
import type { T_GetUsersResponse } from "../../../../types_api/admin/getUsers";
import EditImg from "./_EditImg";
import LogoutImg from "./_LogoutImg";
import DeleteImg from "./_DeleteImg";
import EditUser from "./_EditUser";
import CreateUser from "./_CreateUser";
import LogoutAll from "./_LogoutAll";
import DeleteUser from "./_DeleteUser";

export default function UserManagement(
  { curUser }:
  { curUser: string }
) {
  const [getUsersData, setGetUsersData] = useState<T_FetchArg<T_GetUsersResponse>>({ state: "Fetching...", data: null});
  const [curAction, setCurAction] = useState<JSX.Element | null>(null);

  if (getUsersData.state !== "Fetched successfully!")return (
    <div>
      <Fetcher form={ null } method="GET" setState={ setGetUsersData } state={ getUsersData.state } url="http://localhost:5000/api/admin/get_users" />
      <FetchStateDisplayLarge fetchState={ getUsersData.state } />
    </div>
  );

  return (<>
  {/* Add user */}
    <div>
      <button onClick={ () => setCurAction(
        <CreateUser 
          close={ () => setCurAction(null) }
          onSuccess={ () => { setCurAction(null); setGetUsersData({ state: "Fetching...", data: null }); } }
        />
      )}>Add User</button>
    </div>

    <div className="grid grid-cols-6 text-center">
      <div className="font-bold border-b-2">Username</div>
      <div className="font-bold border-b-2">Admin</div>
      <div className="font-bold border-b-2">Edit</div>
      <div className="font-bold border-b-2">Sessions</div>
      <div className="font-bold border-b-2">Logout</div>
      <div className="font-bold border-b-2">Delete</div>

      { getUsersData.data.users.map((data, index) =>
        <>
          <div key={`${index}-username`}>{ curUser === data.name? `[${data.name}]` : data.name }</div>
          <div key={`${index}-admin`}>{ data.admin? "Admin" : "" }</div>

          <button key={`${index}-edit`} className="m-auto" onClick={ () => setCurAction(
            <EditUser
              admin={ data.admin }
              close={ () => setCurAction(null) }
              username={ data.name }
              mayModifyAdmin={ curUser === data.name }
              onSuccess={ () => { setCurAction(null); setGetUsersData({ "state": "Fetching...", "data": null}); } }
            />
          )}><EditImg /></button>

          <div>{ data.sessionsCount }</div>

          { data.sessionsCount === 0? <div key={`${index}-logout`}></div> :
            <button key={`${index}-logout`} className="m-auto" onClick={ () => setCurAction(
              <LogoutAll
                close={ () => setCurAction(null) }
                onSuccess={ () => { setCurAction(null); setGetUsersData({ "state": "Fetching...", "data": null}); } }
                username={ data.name }
              />
            )}><LogoutImg /></button>
          }

          { curUser === data.name? <div key={`${index}-no-delete`}></div> :
            <button key={`${index}-delete`} className="m-auto" onClick={ () => setCurAction(
              <DeleteUser
                close={ () => setCurAction(null) }
                onSuccess={ () => { setCurAction(null); setGetUsersData({ "state": "Fetching...", "data": null}); } }
                username={ data.name }
              />
            )}><DeleteImg /></button>
          }
        </>
      ) }

      {/* <InputOverlay child={ <div>X</div> } /> */}
    </div>

    { curAction }
  </>);
}