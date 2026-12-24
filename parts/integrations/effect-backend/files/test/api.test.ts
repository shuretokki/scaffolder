import { BunHttpServer } from "@effect/platform-bun";
import { expect, test } from "bun:test";
import { Effect, Layer } from "effect";
import { HttpClient, HttpClientRequest, HttpRouter } from "effect/http";
import { HttpApiClient } from "effect/http-api";
import { backendApi } from "../src/api";
import { backendRoutes } from "../src/server";

test("serves typed responses, rejects invalid names and publishes OpenAPI", async () => {
  const server = HttpRouter.serve(backendRoutes).pipe(
    Layer.provideMerge(BunHttpServer.layerTest),
  );

  await Effect.gen(function* () {
    const api = yield* HttpApiClient.make(backendApi);
    expect(yield* api.system.health()).toEqual({ status: "healthy" });
    expect(
      yield* api.system.greet({ payload: { name: "Ada" } }),
    ).toEqual({
      message: "Hello, Ada!",
    });

    const req = HttpClientRequest.post("/greet").pipe(
      HttpClientRequest.bodyJsonUnsafe({ name: 42 }),
    );
    const res = yield* HttpClient.execute(req);
    expect(res.status).toBe(400);

    const spec = yield* HttpClient.get("/openapi.json");
    expect(spec.status).toBe(200);
    expect(yield* spec.json).toMatchObject({
      paths: {
        "/health": {
          get: {
            responses: { "200": { description: expect.any(String) } },
          },
        },
        "/greet": {
          post: {
            responses: { "400": { description: expect.any(String) } },
          },
        },
      },
    });
  }).pipe(Effect.provide(server), Effect.runPromise);
});
