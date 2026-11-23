import Login from "./auth_pages/Login";

export default function App() {
  const urlSearchParams = new URLSearchParams(window.location.search);

  if (urlSearchParams.get("login") === "required") return <Login />;

  return (
    <>
      TEST
    </>
  )
}
