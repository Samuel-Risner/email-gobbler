export default function Small(
  { img: Img, imgCSS }:
  { img: React.FunctionComponent<React.SVGProps<SVGSVGElement>>, imgCSS: string }
) {
  return (
    <div className="w-25 aspect-square">
      <Img className={`w-full h-full ${imgCSS}`} />
    </div>
  );
}