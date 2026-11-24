export default function Large(
  { text, img: Img, imgCSS }:
  { text: string, img: React.FunctionComponent<React.SVGProps<SVGSVGElement>>, imgCSS: string }
) {
  return (
    <div>
      <div className="w-25 aspect-square">
        <Img className={`w-full h-full ${imgCSS}`} />
      </div>

      <div className="text-xl font-bold">{ text }</div>
    </div>
  );
}