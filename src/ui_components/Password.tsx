import { useState, type InputHTMLAttributes } from "react";
import PasswordSetHide from "../icons/PasswordSetHide";
import PasswordSetShow from "../icons/PasswordSetShow";

type InputProps = InputHTMLAttributes<HTMLInputElement>;

export default function Password(
  { reportInvalid, reportValid, invalid, ...args }:
  { reportInvalid?: () => void, reportValid?: () => void, invalid?: boolean } & InputHTMLAttributes<HTMLInputElement>
) {
  const [showPassword, setShowPassword] = useState<boolean>(false);
  const [value, setValue] = useState<string>("");

  const updateValue = (e: React.ChangeEvent<HTMLInputElement>) => {
    const v = e.target.value;
    setValue(v);

    if (args.minLength && v.length < args.minLength && reportInvalid) return reportInvalid();
    if (args.maxLength && v.length > args.maxLength && reportInvalid) return reportInvalid();

    if (reportValid) reportValid();
  }

  return(
    <>
      <div className="flex flex-row w-40">
        <input
          className={ `bg-gray-200 border-2 border-gray-200 px-2 rounded-md w-33 ${invalid === true? " border-red-500" : ""}` }
          type={showPassword ? "text" : "password"}
          value={ value }
          onChange={ updateValue }
          {...args}
        />

        <div className="flex grow"></div>

        <button onClick={ () => setShowPassword(!showPassword) } type="button">
          { showPassword? <PasswordSetHide /> : <PasswordSetShow />}
        </button>
      </div>

      { args.minLength === undefined? <></> : <div className="text-sm">Minimum length: { args.minLength }</div> }
      { args.maxLength === undefined? <></> : <div className="text-sm">Maximum length: { args.maxLength }</div> }
    </>
  );
}