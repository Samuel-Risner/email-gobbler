import Large from "./_large";
import type { T_FetchStates } from "./types";

import ROTATING_ARROWS_SVG from "./../assets/fetching/rotating_circles.svg?react";
import CHECK_SVG from "./../assets/fetching/check.svg?react";
import ERROR_SVG from "./../assets/fetching/error.svg?react";

export default function FetchStateDisplayLarge(
  { fetchState }:
  { fetchState: T_FetchStates}
) {
  switch (fetchState) {
    case "Fetching...": return <Large text="Loading..." img={ ROTATING_ARROWS_SVG } imgCSS="fill-black animate-spin" />;
    case "Fetched successfully!": return <Large text="Finished loading!" img={ CHECK_SVG } imgCSS="fill-green-500" />;
    case "Network error :(": return <Large text="Network Error" img={ ERROR_SVG } imgCSS="fill-red-500" />;
    case "Invalid request :(": return <Large text="Bad Request" img={ ERROR_SVG } imgCSS="fill-red-500" />;
    case "Invalid response :(": return <Large text="Invalid Server Response" img={ ERROR_SVG } imgCSS="fill-red-500" />;
    
    default: return <></>;
  }
}