import { useState, type InputHTMLAttributes } from "react";

export default function Input(
  { reportInvalid, reportValid, validChars, validCharsHumanReadable, invalid, ...args }:
  { reportInvalid?: () => void, reportValid?: () => void, validChars?: string, validCharsHumanReadable?: string, invalid?: boolean } & InputHTMLAttributes<HTMLInputElement>
) {
  const [value, setValue] = useState<string>("");

  const updateValue = (e: React.ChangeEvent<HTMLInputElement>) => {
    const v = e.target.value;
    setValue(v);

    if (args.minLength && v.length < args.minLength && reportInvalid) return reportInvalid();
    if (args.maxLength && v.length > args.maxLength && reportInvalid) return reportInvalid();

    if (validChars && reportInvalid) {
      for (const char of v) {
        if (!validChars.includes(char)) return reportInvalid();
      }
    }

    if (reportValid) reportValid();
  }

  return (<>
    <input
      className={`bg-gray-200 border-gray-200 px-2 rounded-md w-40 border-2 ${invalid === true? " border-red-500" : ""}`}
      value={ value }
      onChange={ updateValue }
      {...args}
    />
    
    { args.minLength === undefined? <></> : <div className="text-sm">Minimum length: { args.minLength }</div> }
    { args.maxLength === undefined? <></> : <div className="text-sm">Maximum length: { args.maxLength }</div> }
    { validChars === undefined || validCharsHumanReadable === undefined? <></> : <div className="text-sm">Valid chars: { validCharsHumanReadable }</div> }
  </>);
}