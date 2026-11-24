import type { T_FetchStates } from "./types";

import ROTATING_ARROWS_SVG from "./../assets/fetching/rotating_circles.svg?react";
import CHECK_SVG from "./../assets/fetching/check.svg?react";
import ERROR_SVG from "./../assets/fetching/error.svg?react";
import Small from "./_small";

export default function FetchStateDisplaySmall(
  { fetchState }:
  { fetchState: T_FetchStates}
) {
  switch (fetchState) {
    case "Fetching...": return <Small img={ ROTATING_ARROWS_SVG } imgCSS="fill-black animate-spin" />;
    case "Fetched successfully!": return <Small img={ CHECK_SVG } imgCSS="fill-green-500" />;
    case "Network error :(": return <Small img={ ERROR_SVG } imgCSS="fill-red-500" />;
    case "Invalid request :(": return <Small img={ ERROR_SVG } imgCSS="fill-red-500" />;
    case "Invalid response :(": return <Small img={ ERROR_SVG } imgCSS="fill-red-500" />;
    
    default: return <></>;
  }
}