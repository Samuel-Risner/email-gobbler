import { useState, type InputHTMLAttributes } from "react";
import PasswordSetHide from "../icons/PasswordSetHide";
import PasswordSetShow from "../icons/PasswordSetShow";

type InputProps = InputHTMLAttributes<HTMLInputElement>;

export default function Password({ ...args }: InputProps) {
  const [showPassword, setShowPassword] = useState<boolean>(false);

  return(
    <div className="flex flex-row w-40">
      <input className="bg-gray-200 px-2 rounded-md w-33" {...args} type={showPassword ? "text" : "password"} />

      <div className="flex grow"></div>

      <button onClick={ () => setShowPassword(!showPassword) } type="button">
        { showPassword? <PasswordSetHide /> : <PasswordSetShow />}
      </button>
    </div>
  );
}