import React, { useState } from "react";
import type { T_SettingsPage } from "./types";
import SettingsNavBar from "./_SettingsNavBar";

export default function Settings(
  { curUser }:
  { curUser: string }
) {
  const [settingsPage, setSettingsPage] = useState<[T_SettingsPage, React.JSX.Element]>(["General", <div>TODO</div>]);

  return (
    <div className="flex flex-row">
      <SettingsNavBar
        settingsPage={ settingsPage }
        setSettingsPage={ setSettingsPage }
        curUser={ curUser }
      />

      { settingsPage[1] }
    </div>
  );
}