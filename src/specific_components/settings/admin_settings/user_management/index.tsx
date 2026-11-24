import { useState } from "react";
import type { T_FetchStates } from "../../../../Fetcher/types";
import FetchStateDisplayLarge from "../../../../Fetcher/FetchStateDisplayLarge";
import Fetcher from "../../../../Fetcher/Fetcher";

export default function UserManagement() {
  const [getUsersFetchState, setGetUsersFetchState] = useState<T_FetchStates>("Fetching...");

  
  // if (getUsersFetchState !== "Fetched successfully!") return <FetchStateDisplayLarge fetchState={ getUsersFetchState } />
  
  return (
    <div>
      <Fetcher form={ null } method="GET" setState={ setGetUsersFetchState } state={ getUsersFetchState } url="/api/admin/get_users" />
      { getUsersFetchState === "Fetched successfully!"? <></> : <FetchStateDisplayLarge fetchState={ getUsersFetchState } /> }
      TODO
    </div>
  );
}