import svelte from "eslint-plugin-svelte";
import svelteParser from "svelte-eslint-parser";

const svelteFiles = ["**/*.svelte"];

export default [
  ...svelte.configs.recommended.map((config) => ({
    ...config,
    files: svelteFiles,
  })),
  {
    files: svelteFiles,
    languageOptions: {
      parser: svelteParser,
    },
  },
];
