# API Docs

# Where the types are in the code

Server (Python): `src/types_api`

Web (TypeScript): `src/types_api`

## General

### `/api/login`

Client:

> Method: `POST` <br>
> Type: `HTML form data`
>
> keys: `username` and `password`

Server

> Type: `JSON` and `Cookie`
>
> JSON:
> ```ts
> {
>   "success": true,
>   "errMsg": null
> } | {
>   "success": false,
>   "errMsg": string
> }
> ```
>
> Cookie: `__auth_token` and `__auth_user`

## Admin



### `/api/admin/create_user`

Client:

> Method: `POST` <br>
> Type: `HTML form data`
>
> keys: `username`, `password` and `isAdmin`

Server

> Type: `JSON`
>
> JSON:
> ```ts
> {
>   "success": true,
>   "errMsg": null
> } | {
>   "success": false,
>   "errMsg": string
> }
> ```



### `/api/admin/edit_user`



### `/api/admin/get_users`

Client:

> Method: `GET` <br>
> Type: `fetch`

Server

> Type: `JSON`
>
> JSON:
> ```ts
> {
>   "success": { "name": string, "admin": boolean }[],
>   "curUser": string // username of the admin sending the request
> }
> ```

### `/api/admin/edit_user`

Client:

> Method: `POST` <br>
> Type: `HTML form data`
>
> keys: `oldUsername`, `newUsername`, `newPassword` and `makeAdmin`
>
> if `makeAdmin` is equal to `on` the user should be made an admin, otherwise admin privileges should be removed (a user may not remove their own admin privileges)

Server

> Type: `JSON`
>
> JSON:
> ```ts
> {
>   "success": true,
>   "errMsg": null
> } | {
>   "success": false,
>   "errMsg": string
> }
> ```

### `/api/admin/logout_all`

Client:

> Method: `POST` <br>
> Type: `HTML form data`
>
> keys: `username`

Server

> Type: `JSON`
>
> JSON:
> ```ts
> {
>   "success": true,
>   "errMsg": null
> } | {
>   "success": false,
>   "errMsg": string
> }
> ```