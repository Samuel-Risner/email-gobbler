import type { InputHTMLAttributes } from "react";

type InputProps = InputHTMLAttributes<HTMLInputElement>;

export default function Input({ ...args }: InputProps) {
  return <input className="bg-gray-200 px-2 rounded-md w-40" {...args} />;
}