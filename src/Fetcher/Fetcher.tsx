import { useEffect } from "react";
import type { T_FetchArg, T_FetchStates } from "./types";

export default function Fetcher<T>(
  { url , method, form, setState, state }:
  { url: string, method: "GET" | "POST", form: HTMLFormElement | null, setState: (data: T_FetchArg<T>) => void, state: T_FetchStates }
) {  
  useEffect(() => {(async () => {
    if (state !== "Fetching...") return;

    let f;
    
    try {
      if (method === "POST" && form !== null) {
        const fd = new FormData(form);
        f = await fetch(url, { method: "POST", body: fd, credentials: "include" }); // TODO: remove <credentials: "include">

      } else if (method === "GET") {
        f = await fetch(url, { method: "GET", credentials: "include" }); // TODO: remove <credentials: "include">

      } else {
        // should not happen (if using TypeScript)
        return console.debug("Invalid method");
      }

    } catch (e) {
      console.error(e);
      return setState({ state: "Network error :(", data: null });
    }

    if (!f.ok) return setState({ state: "Invalid request :(", data: null });

    let j: T;

    try {
      j = await f.json();
    } catch (_) {
      return setState({ state: "Invalid response :(", data: null });
    }

    setState({ state: "Fetched successfully!", data: j });
  
  })();}, [state]);

  return (<></>);
}