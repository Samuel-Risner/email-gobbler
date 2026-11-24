export default function MainNavBar(
  { goToSettings }:
  { goToSettings: () => void }
) {
  return (
    <div className="flex flex-row bg-sky-500">
      <div>Email Gobbler</div>
      <div>username</div>
      <button onClick={ goToSettings }>SETTINGS</button>
    </div>
  );
}