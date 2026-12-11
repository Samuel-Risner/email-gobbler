import type { JSX } from "react/jsx-runtime";
import CloseIcon from "../icons/Close";
import SubmitButton from "../ui_components/SubmitButton";
import ErrorText from "../ui_components/ErrorText";

export default function InputOverlay(
  { child, close, title, fetching, startFetching, formRef, errMsg, disableSubmit, submitText }:
  { child: JSX.Element, close: () => void, title: string, fetching: boolean, startFetching: () => void, formRef: React.RefObject<HTMLFormElement | null> | null, errMsg: string | null, disableSubmit: boolean, submitText: string }
) {
  return (
    <div>
      <div className="w-screen h-screen bg-gray-500/70 absolute top-0 left-0 flex items-center justify-center">
        <div className="bg-white flex flex-col border-2 border-fray-500 rounded-xl p-4">

          <div className="flex flex-row pb-8">
            <div className="font-bold text-lg">{ title }</div>
            <div className="flex grow"></div>
            <button disabled={ fetching } onClick={ close }><CloseIcon /></button>
          </div>

          <form ref={ formRef } className="flex flex-col gap-2 items-center justify-center">
            { child }

            <div className="pt-4">
              <SubmitButton text={ submitText } disabled={ disableSubmit } fetching={ fetching } onClick={ (e) => { e.preventDefault(); startFetching(); }} />
            </div>
          </form>

          { errMsg === null? <></> : <ErrorText text={ errMsg } /> }

        </div>
      </div>
    </div>
  );
}