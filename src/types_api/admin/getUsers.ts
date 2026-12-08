type T_User = {
    name: string
    admin: boolean
}

export type T_GetUsersResponse = {
    users: T_User[]
}