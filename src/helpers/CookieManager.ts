import CONSTANTS from "../constants/constants";

export default class CookieManager {

    /**
     * [username, authToken][]
     */
    private cookies: [string, string][];

    constructor() {
        this.cookies = [];

        this.loadCookiesInitial();
    }

    private loadCookiesInitial(): void {
        const d = localStorage.getItem(CONSTANTS.COOKIES.COOKIE_LS_KEY);

        if (d === null) return this.saveCookiesToLS();

        this.cookies = JSON.parse(d);
    }

    private saveCookiesToLS(): void {
        localStorage.setItem(CONSTANTS.COOKIES.COOKIE_LS_KEY, JSON.stringify(this.cookies));
    }

    private getCookieDict(): Map<string, string> {
        const res = new Map();
        const cookieString = document.cookie;

        for (const cookie of cookieString.split(";")) {
            const cookieParts = cookie.trim().split("=");
            if (cookieParts.length != 2) continue;

            res.set(cookieParts[0], cookieParts[1]);
        }

        return res;
    }

    public saveCurCookie(): void {
        const cookieDict = this.getCookieDict();

        const username = cookieDict.get(CONSTANTS.COOKIES.AUTH_USERNAME_COOKIE_NAME);
        const authToken = cookieDict.get(CONSTANTS.COOKIES.AUTH_TOKEN_COOKIE_NAME);

        if (username === undefined || authToken === undefined) return;

        // check if already exists
        for (const d of this.cookies) {
            if (d[0] === username && d[1] === authToken) return;
        }

        this.cookies.push([username, authToken]);

        this.saveCookiesToLS();
    }

    public getCurUser(): string | null {
        const cookieDict = this.getCookieDict();

        const username = cookieDict.get(CONSTANTS.COOKIES.AUTH_USERNAME_COOKIE_NAME);
        const authToken = cookieDict.get(CONSTANTS.COOKIES.AUTH_TOKEN_COOKIE_NAME);

        if (username === undefined || authToken === undefined) return null;

        return username;
    }

    public getAvailableUsers(): [string, string][] {
        return this.cookies;
    }

    public applyCookie(username: string, authToken: string) {
        document.cookie = `${CONSTANTS.COOKIES.AUTH_USERNAME_COOKIE_NAME}=${username}; path=/;`;
        document.cookie = `${CONSTANTS.COOKIES.AUTH_TOKEN_COOKIE_NAME}=${authToken}; path=/;`;
    }

    private removeCookies(username: string, authToken: string) {
        document.cookie = `${CONSTANTS.COOKIES.AUTH_USERNAME_COOKIE_NAME}=${username}; path=/; expires=Thu, 01 Jan 1970 00:00:00 UTC;`;
        document.cookie = `${CONSTANTS.COOKIES.AUTH_TOKEN_COOKIE_NAME}=${authToken}; path=/; expires=Thu, 01 Jan 1970 00:00:00 UTC;`;
    }

    public remove_data(username: string, token: string): boolean {
        for (let i = 0; i < this.cookies.length; i++) {
            if (this.cookies[i][0] === username && this.cookies[i][1] === token) {
                this.cookies.splice(i, 1); // remove
                this.saveCookiesToLS();
                this.removeCookies(username, token);

                return true
            }
        }

        return false;
    }

}