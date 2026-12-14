import UserManagement from "./admin_settings/user_management";
import Logout from "./general_settings/logout";
import SwitchUser from "./general_settings/switch_user";
import type { T_SettingsPage } from "./types";

export default function SettingsNavBar(
  { settingsPage, setSettingsPage, curUser, logout, goToSwitch }:
  { settingsPage: [T_SettingsPage, React.JSX.Element], setSettingsPage: (page: [T_SettingsPage, React.JSX.Element]) => void, curUser: string, logout: () => void, goToSwitch: () => void }
) {
  return (
    <div className="flex flex-col bg-gray-400">
      <button onClick={ () => setSettingsPage(["General", <div>TODO</div>]) } disabled={ settingsPage[0] === "General" }>General</button>

      <button onClick={ () => setSettingsPage(["Logout", <Logout logout={ logout } />]) } disabled={ settingsPage[0] === "Logout" }>Logout</button>
      
      <button onClick={ () => setSettingsPage(["SwitchUser", <SwitchUser goToSwitch={ goToSwitch } />]) } disabled={ settingsPage[0] === "SwitchUser" }>Switch User</button>

      <div className="font-bold">Admin Settings</div>
      
      <button onClick={ () => setSettingsPage(["Admin_UserManagement", <UserManagement curUser={ curUser }/>]) } disabled={ settingsPage[0] === "Admin_UserManagement" }>User Management</button>
    </div>
  )
}