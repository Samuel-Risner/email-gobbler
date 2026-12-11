import { useState, type ChangeEvent, type InputHTMLAttributes } from "react";

interface ToggleProps extends Omit<InputHTMLAttributes<HTMLInputElement>, "type"> {
  labelText: string;
  checked: boolean;
}

export default function Toggle(
  { labelText, checked, ...args }: ToggleProps
) {
  const [toggled, setToggled] = useState<boolean>(checked);

  return (
    <div className="flex flex-row">
      <label htmlFor={ args.id } className={ `${toggled? "" : "line-through"}` }>{ labelText }</label>
      <input checked={ toggled } type="checkbox" className="" { ...args } onChange={ (e: ChangeEvent<HTMLInputElement>) => setToggled(e.target.checked)} />
    </div>
  )
}