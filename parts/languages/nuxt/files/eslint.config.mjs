import { existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
import withNuxt from "./.nuxt/eslint.config.mjs";
import betterTailwindcss from "eslint-plugin-better-tailwindcss";
import oxlint from "eslint-plugin-oxlint";
import vuejsAccessibility from "eslint-plugin-vuejs-accessibility";
import tseslint from "typescript-eslint";

const tsFiles = ["{app,server,tests}/**/*.{ts,tsx,mts,cts}"];
const vueFiles = ["{app,server,tests}/**/*.vue"];
const typedFiles = [...tsFiles, ...vueFiles];
const typedPresets = [
  ...tseslint.configs.strictTypeChecked,
  ...tseslint.configs.stylisticTypeChecked,
]
  .filter((config) => config.rules)
  .map(({ name, rules }) => ({ name, rules, files: typedFiles }));

const tailwindEntry = fileURLToPath(new URL("./app/assets/css/main.css", import.meta.url));
const oxlintConfig = fileURLToPath(new URL("./.config/oxlint.config.ts", import.meta.url));

export default withNuxt(
  betterTailwindcss.configs["correctness-error"],
  ...vuejsAccessibility.configs["flat/recommended"],
  {
    settings: {
      "better-tailwindcss": existsSync(tailwindEntry) ? { entryPoint: tailwindEntry } : {},
    },
  },
  ...typedPresets,
  {
    files: tsFiles,
    languageOptions: { parser: tseslint.parser },
  },
  {
    files: vueFiles,
    languageOptions: { parserOptions: { parser: tseslint.parser } },
  },
  {
    files: typedFiles,
    languageOptions: {
      parserOptions: {
        projectService: true,
        tsconfigRootDir: import.meta.dirname,
        extraFileExtensions: [".vue"],
      },
    },
  },
  ...(await oxlint.buildFromConfigFile(oxlintConfig)),
).override("nuxt/typescript/setup", {
  plugins: { "@typescript-eslint": tseslint.plugin },
});
