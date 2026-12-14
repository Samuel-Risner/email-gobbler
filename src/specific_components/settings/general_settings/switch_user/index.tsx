export default function SwitchUser(
  { goToSwitch }:
  { goToSwitch: () => void }
) {
  return (
    <button onClick={ goToSwitch }>SWITCH</button>
  );
}