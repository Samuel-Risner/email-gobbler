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



### `api/logout`



Client:

> Method: `GET` <br>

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
> Remove cookies: `__auth_token` and `__auth_user`



### `api/logout_fetch`



Client:

> Method: `POST` <br>
> Type: `HTML form data`
>
> keys: `username` and `token`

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



### `api/logout_all`



Client:

> Method: `GET` <br>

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
> Remove cookies: `__auth_token` and `__auth_user`



### `/api/token_valid`



Client:

> Method: `POST` <br>
> Type: `HTML form data`
>
> keys: `username` and `token`

Server

> Type: `JSON`
>
> JSON:
> ```ts
> {
>   "success": true,
>   "errMsg": null,
>   "valid": boolean
> } | {
>   "success": false,
>   "errMsg": string,
>   "valid": false
> }
> ```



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
>   "success": boolean
>   "users": { "name": string, "admin": boolean, sessionsCount: number }[]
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
>
> `newPassword` is optional/can be empty if it should not be changed
>
> `newUsername` is optional/can be empty if it should not be changed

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

Notes:

All sessions of the user being edited will be invalidated if the API call succeeds.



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



### `/api/admin/delete_user`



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