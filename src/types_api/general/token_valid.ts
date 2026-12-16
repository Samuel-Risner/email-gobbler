export type T_API_TokenValid_Res = {
    success: true,
    errMsg: null,
    valid: boolean
} | {
    success: false,
    errMsg: string,
    valid: false
}