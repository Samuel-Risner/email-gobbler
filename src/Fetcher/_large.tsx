export default function Large(
  { text, img: Img, imgCSS }:
  { text: string, img: React.FunctionComponent<React.SVGProps<SVGSVGElement>>, imgCSS: string }
) {
  return (
    <div>
      <div>
        <Img className={imgCSS} />
      </div>

      <div>{ text }</div>
    </div>
  );
}