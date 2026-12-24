import { defineConfig } from 'html-validate';
import source from './htmlvalidate.config.mjs';

export default defineConfig({
  ...source,
  rules: {
    ...source.rules,
    'attribute-boolean-style': 'off',
    'no-trailing-whitespace': 'off',
    'void-style': 'off',
  },
});
