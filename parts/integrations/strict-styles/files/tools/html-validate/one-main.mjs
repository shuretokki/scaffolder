import { Rule } from 'html-validate';

/** @param {import('html-validate').HtmlElement} node */
function isMainLandmark(node) {
  if (node.nominalRole !== 'main') {
    return false;
  }
  for (let ancestor = /** @type {typeof node | null} */ (node); ancestor; ancestor = ancestor.parent) {
    if (ancestor.is('template') || ancestor.hasAttribute('hidden') || ancestor.hasAttribute('inert')
      || ancestor.getAttributeValue('aria-hidden')?.toLowerCase() === 'true') {
      return false;
    }
  }
  return true;
}

export default class OneMain extends Rule {
  setup() {
    this.on('dom:ready', ({ document }) => {
      const mains = document.querySelectorAll('main, [role]').filter(isMainLandmark);
      if (mains.length === 1) {
        return;
      }

      this.report({
        node: mains[1] ?? document.querySelector('html'),
        message: `Provide exactly one main landmark (found ${mains.length}).`,
      });
    });
  }
}
