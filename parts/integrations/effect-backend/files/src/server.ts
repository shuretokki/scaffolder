/** @fileoverview Import these routes to test with a separate listener. */
import { BunHttpServer, BunRuntime } from "@effect/platform-bun";
import { Effect, Layer } from "effect";
import { HttpRouter } from "effect/http";
import { HttpApiBuilder } from "effect/http-api";
import { backendApi } from "./api";

const systemHandlers = HttpApiBuilder.group(
  backendApi,
  "system",
  (group) =>
    group.handleAll({
      health: () => Effect.succeed({ status: "healthy" as const }),
      greet: ({ payload }) =>
        Effect.succeed({ message: `Hello, ${payload.name}!` }),
    }),
);

export const backendRoutes = HttpApiBuilder.layer(backendApi, {
  openapiPath: "/openapi.json",
}).pipe(Layer.provide(systemHandlers));

if (import.meta.main) {
  HttpRouter.serve(backendRoutes).pipe(
    Layer.provide(
      BunHttpServer.layer({ hostname: "127.0.0.1", port: 3001 }),
    ),
    Layer.launch,
    BunRuntime.runMain,
  );
}
