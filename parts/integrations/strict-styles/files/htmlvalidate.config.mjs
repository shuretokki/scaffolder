import { defineConfig } from 'html-validate';
import ImgDimensions from '../../tools/html-validate/img-dimensions.mjs';
import OneMain from '../../tools/html-validate/one-main.mjs';

export default defineConfig({
  root: true,
  extends: ['html-validate:recommended'],
  plugins: [{
    name: 'design',
    rules: {
      'design/img-dimensions': ImgDimensions,
      'design/one-main': OneMain,
    },
  }],
  rules: {
    'doctype-style': 'off',
    'void-style': ['error', { style: 'selfclosing' }],
    'unique-landmark': 'error',
    'input-missing-label': 'error',
    'heading-level': 'error',
    'empty-heading': 'error',
    'no-inline-style': ['error', { allowedProperties: [], allowVariables: false }],
    'no-style-tag': ['error', { allowTemplate: false }],
    'design/img-dimensions': 'error',
    'design/one-main': 'error',
  },
});
