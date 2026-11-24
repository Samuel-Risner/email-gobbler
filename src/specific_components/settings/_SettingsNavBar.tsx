import UserManagement from "./admin_settings/_UserManagement";
import type { T_SettingsPage } from "./types";

export default function SettingsNavBar(
  { settingsPage, setSettingsPage }:
  { settingsPage: [T_SettingsPage, React.JSX.Element], setSettingsPage: (page: [T_SettingsPage, React.JSX.Element]) => void }
) {
  return (
    <div className="flex flex-col bg-gray-400">
      <button onClick={ () => setSettingsPage(["General", <div>TODO</div>]) } disabled={ settingsPage[0] === "General" }>General</button>
      <div className="font-bold">Admin Settings</div>
      <button onClick={ () => setSettingsPage(["Admin_UserManagement", <UserManagement />]) } disabled={ settingsPage[0] === "Admin_UserManagement" }>User Management</button>
    </div>
  )
}