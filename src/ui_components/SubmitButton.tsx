import { useState, type ChangeEvent, type ButtonHTMLAttributes } from "react";

interface BtnProps extends Omit<ButtonHTMLAttributes<HTMLButtonElement>, "type"> {
  text: string;
  fetching: boolean;
}

export default function SubmitButton(
  { text, fetching, ...args }: BtnProps
) {
  return <button className="bg-sky-500 pb-1 px-2 rounded-lg disabled:bg-sky-500/50" type="submit" disabled={ fetching } { ...args }>{ text }</button>
}