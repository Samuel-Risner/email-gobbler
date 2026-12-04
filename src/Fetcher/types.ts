type T_FetchStates_NoData = "Not fetched yet" | "Fetching..." | "Network error :(" | "Invalid request :(" | "Invalid response :(";
type T_FetchStates_Data = "Fetched successfully!";

export type T_FetchStates = T_FetchStates_NoData | T_FetchStates_Data;

export type T_FetchArg<T> = {
    state: T_FetchStates_NoData,
    data: null
} | {
    state: T_FetchStates_Data,
    data: T
}