import { Schema } from "effect";
import {
  HttpApi,
  HttpApiEndpoint,
  HttpApiError,
  HttpApiGroup,
} from "effect/http-api";

/** Import this contract to generate a client without opening a listener. */
export const backendApi = HttpApi.make("backend").add(
  HttpApiGroup.make("system").add(
    HttpApiEndpoint.get("health", "/health", {
      success: Schema.Struct({ status: Schema.Literal("healthy") }),
    }),
    HttpApiEndpoint.post("greet", "/greet", {
      payload: Schema.Struct({ name: Schema.String }),
      success: Schema.Struct({ message: Schema.String }),
      error: HttpApiError.BadRequestNoContent,
    }),
  ),
);
