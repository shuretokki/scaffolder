import { defineConfig, devices } from "@playwright/test";

export default defineConfig({
  testDir: "../../test/e2e",
  outputDir: "../../reports/playwright",
  projects: [
    { name: "desktop", use: devices["Desktop Chrome"] },
    { name: "phone", use: devices["Pixel 7"] },
    { name: "firefox", use: devices["Desktop Firefox"] },
  ],
});
