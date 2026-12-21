import { createRequire } from 'node:module'
import { resolve } from 'node:path'

const requireFromStylelint = createRequire(import.meta.resolve('stylelint/package.json'))
const { definitionSyntax, find, findAll, generate, ident, lexer, parse, tokenize, tokenTypes } = requireFromStylelint('css-tree')

export { definitionSyntax, find, findAll, generate, lexer }

export function keyword(value) {
  return ident.decode(value).toLowerCase()
}

export function parseValue(value) {
  try {
    return parse(value, {
      context: 'value',
      parseCustomProperty: true,
      onParseError(error) { throw error }
    })
  } catch (error) {
    if (error.name !== 'SyntaxError') {throw error}
    return null
  }
}

export function hasLiteral(value, { lengths = false, hex = false }) {
  let found = false
  tokenize(value, (type, start, end) => {
    if (lengths && type === tokenTypes.Dimension) {
      found ||= /^[+-]?(?:\d*\.)?\d+(?:e[+-]?\d+)?(?:px|rem)$/.test(keyword(value.slice(start, end)))
    }
    if (hex && type === tokenTypes.Hash) {
      found ||= /^#(?:[\da-f]{3,4}|[\da-f]{6}|[\da-f]{8})$/.test(keyword(value.slice(start, end)))
    }
  })
  return found
}

function isTokenBlock(node, selector) {
  if (node?.type !== 'rule' || !selector.test(node.selector.trim())) {return false}
  let parent = node.parent
  while (parent?.type === 'atrule') {parent = parent.parent}
  return parent?.type === 'root'
}

function isTopLevelTheme(node) {
  return node?.type === 'atrule' && node.name.toLowerCase() === 'theme' && node.parent?.type === 'root'
}

export function isTokenDefinitionBlock(node, file, tokenFiles) {
  if (!file) {return false}
  if (resolve(file) === resolve(tokenFiles.theme)) {
    return isTokenBlock(node, /^(?::root|\.dark)$/i) || isTopLevelTheme(node)
  }
  return isDensityBlock(node, file, tokenFiles.density)
}

export function isDensityFile(file, densityFile) {
  return Boolean(file) && resolve(file) === resolve(densityFile)
}

export function isDensityBlock(node, file, densityFile) {
  return isDensityFile(file, densityFile)
    && (isTokenBlock(node, /^:root(?:\[[^\]]+\]|:not\(\[[^\]]+\]\))*$/i) || isTopLevelTheme(node))
}
