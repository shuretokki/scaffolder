import tsParser from "@babel/eslint-parser";
import svelte from "eslint-plugin-svelte";
import svelteParser from "svelte-eslint-parser";

const svelteFiles = ["**/*.svelte"];

export const svelteLanguageOptions = {
  parser: svelteParser,
  parserOptions: {
    parser: { ts: tsParser },
    requireConfigFile: false,
    babelOptions: {
      babelrc: false,
      configFile: false,
      parserOpts: { plugins: ["typescript"] },
    },
  },
};

export default [
  ...svelte.configs.recommended.map((config) => ({
    ...config,
    files: svelteFiles,
  })),
  {
    files: svelteFiles,
    languageOptions: svelteLanguageOptions,
  },
];
