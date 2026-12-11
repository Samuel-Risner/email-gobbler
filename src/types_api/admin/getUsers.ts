type T_User = {
    name: string
    admin: boolean
    sessionsCount: number
}

export type T_API_Admin_GetUsers_Res = {
    success: boolean,
    users: T_User[]
}