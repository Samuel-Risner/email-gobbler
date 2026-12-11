export default function ErrorText(
  { text }:
  { text: string }
) {
  return (
    <div className="text-red-500">
      { text }
    </div>
  );
}