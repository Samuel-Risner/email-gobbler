import { useEffect } from "react";
import type { T_FetchStates } from "./types";

export default function Fetcher<T>(
  { url , method, form, setState, state }:
  { url: string, method: "GET" | "POST", form: HTMLFormElement | null, setState: (state: T_FetchStates, data: T | null) => void, state: T_FetchStates }
) {  
  useEffect(() => {(async () => {
    if (state !== "Fetching...") return;

    let f;
    
    try {
      if (method === "POST" && form !== null) {
        const fd = new FormData(form);
        f = await fetch(url, { method: "POST", body: fd });

      } else if (method === "GET") {
        f = await fetch(url, { method: "GET" });

      } else {
        // should not happen (if using TypeScript)
        return console.debug("Invalid method");
      }

    } catch (_) {
      return setState("Network error :(", null);
    }

    if (!f.ok) return setState("Invalid request :(", null);

    let j: T;

    try {
      j = await f.json();
    } catch (_) {
      return setState("Invalid response :(", null);
    }

    setState("Fetched successfully!", j);
  
  })();}, [state]);

  return (<></>);
}