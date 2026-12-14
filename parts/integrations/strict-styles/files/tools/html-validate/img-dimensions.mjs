import { Rule } from 'html-validate';

const tagTokenTypes = { TAG_OPEN: 6, TAG_CLOSE: 7, ATTR_NAME: 8, ATTR_VALUE: 9 };
const dimensions = ['width', 'height'];
const positiveInteger = /^0*[1-9]\d*$/;

function readImageStartTag() {
  let tag;
  let attribute;

  return ({ type, data, location }) => {
    if (type === tagTokenTypes.TAG_OPEN) {
      const [, closing, name] = data;
      const tagName = name.toLowerCase();
      tag = !closing && (tagName === 'img' || tagName === 'svg')
        ? { name: tagName, location, attributes: new Map() } : undefined;
    }
    if (!tag) return;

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
  };
}

export default class ImgDimensions extends Rule {
  setup() {
    const readTag = readImageStartTag();
    this.on('token', ({ token }) => {
      const tag = readTag(token);
      if (tag) this.checkDimensions(tag);
    });
  }

  checkDimensions({ name, attributes, location }) {
    if (name === 'svg' && !attributes.has('viewbox')) return;
    for (const dimension of dimensions) {
      if (positiveInteger.test(attributes.get(dimension) ?? '')) continue;
      this.report({ node: null, location, message: `Set a positive integer ${dimension} on <${name}>.` });
    }
  }
}
