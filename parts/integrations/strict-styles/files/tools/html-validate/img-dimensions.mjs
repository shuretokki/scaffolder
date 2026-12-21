import { Rule } from 'html-validate';

const tagTokenTypes = /** @type {const} */ ({ TAG_OPEN: 6, TAG_CLOSE: 7, ATTR_NAME: 8, ATTR_VALUE: 9 });
const dimensions = ['width', 'height'];
const positiveInteger = /^0*[1-9]\d*$/;

/**
 * @typedef {import('html-validate').Location} Location
 * @typedef {object} ImageTag
 * @property {string} name
 * @property {Location} location
 * @property {Map<string | undefined, string>} attributes
 * @typedef {(
 *   {type: 6, data: [string, string | undefined, string]} |
 *   {type: 8, data: [string, string]} |
 *   {type: 9, data: [string, string, string, string?]} |
 *   {type: 1 | 2 | 3 | 4 | 5 | 7 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17, data: unknown[]}
 * ) & {location: Location}} Token
 * @typedef {(event: 'token', fn: (event: {token: Token}) => void) => () => void} RegisterTokenListener
 */

/** @returns {(token: Token) => ImageTag | undefined} */
function readImageStartTag() {
  /** @type {ImageTag | undefined} */
  let tag;
  /** @type {string | undefined} */
  let attribute;

  return ({ type, data, location }) => {
    if (type === tagTokenTypes.TAG_OPEN) {
      const [, closing, name] = data;
      const tagName = name.toLowerCase();
      tag = !closing && (tagName === 'img' || tagName === 'svg')
        ? { name: tagName, location, attributes: new Map() } : undefined;
    }
    if (!tag) {
      return undefined;
    }

    if (type === tagTokenTypes.ATTR_NAME) {
      attribute = data[1].toLowerCase();
      tag.attributes.set(attribute, '');
    } else if (type === tagTokenTypes.ATTR_VALUE) {
      tag.attributes.set(attribute, data[2]);
    } else if (type === tagTokenTypes.TAG_CLOSE) {
      const completedTag = tag;
      tag = undefined;
      return completedTag;
    }
    return undefined;
  };
}

export default class ImgDimensions extends Rule {
  setup() {
    const readTag = readImageStartTag();
    /** @type {Rule['on'] & RegisterTokenListener} */ (this.on)('token', ({ token }) => {
      const tag = readTag(token);
      if (tag) {
        this.checkDimensions(tag);
      }
    });
  }

  /** @param {ImageTag} tag */
  checkDimensions({ name, attributes, location }) {
    if (name === 'svg' && !attributes.has('viewbox')) {
      return;
    }
    for (const dimension of dimensions) {
      if (positiveInteger.test(attributes.get(dimension) ?? '')) {
        continue;
      }
      this.report({ node: null, location, message: `Set a positive integer ${dimension} on <${name}>.` });
    }
  }
}
