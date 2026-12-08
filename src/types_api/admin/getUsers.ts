type T_User = {
    name: string
    admin: boolean
    sessionsCount: number
}

export type T_GetUsersResponse = {
    users: T_User[]
}