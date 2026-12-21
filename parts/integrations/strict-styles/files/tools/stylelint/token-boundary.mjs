import stylelint from 'stylelint'
import { definitionSyntax, find, generate, hasLiteral, isDensityBlock, isDensityFile, isTokenDefinitionBlock, keyword, lexer, parseValue } from './css-values.mjs'

const ruleName = 'design/token-boundary'
const colorFunctions = new Set(['rgb', 'rgba', 'hsl', 'hsla', 'hwb', 'lab', 'lch', 'oklab', 'oklch', 'color', 'device-cmyk'])
const symbolicColors = new Set(['currentcolor', 'transparent', 'inherit', 'none'])
const themeToken = /^--(?:ui-)?(?:color|radius|rounded|(?:inset-|drop-)?shadow)(?:-|$)/
const frameToken = /^--(?:breakpoint|frame)(?:-[\w-]+)?$/
const radiusOrShadow = /^(?:border(?:-[\w-]+)?-radius|box-shadow|text-shadow)$/
const valueAtRules = /^(?:apply|container|custom-media|media|supports)$/

function isNamedColor(node) {
  if (node.type !== 'Identifier') {return false}
  const name = keyword(node.name)
  return !name.startsWith('--') && !symbolicColors.has(name) && Boolean(lexer.matchType('color', name).matched)
}

function hasColorLiteral(prop, value) {
  if (find(value, node => node.type === 'Function' && colorFunctions.has(keyword(node.name)))) {return true}
  if (!find(value, isNamedColor)) {return false}
  const match = lexer.matchProperty(prop, value)
  if (match.matched) {return Boolean(find(value, node => isNamedColor(node) && match.isType(node, 'color')))}

  const seen = new Set()
  let found = false
  function walk(ast) {
    if (!ast || found || seen.has(ast)) {return}
    seen.add(ast)
    definitionSyntax.walk(ast, node => {
      if (node.type === 'Type' && node.name === 'color') {found = true}
      else if (node.type === 'Type') {walk(lexer.getType(node.name)?.syntax)}
      else if (node.type === 'Property') {walk(lexer.getProperty(node.name)?.syntax)}
    })
  }
  walk(lexer.getProperty(prop)?.syntax)
  return found
}

function isFontSizeLiteral(node) {
  return node.type === 'Percentage' || (node.type === 'Dimension'
    && Boolean(lexer.matchType('length', generate(node)).matched))
}

function isRadiusOrShadowLiteral(node) {
  return node.type === 'Dimension' || node.type === 'Percentage' || node.type === 'Number'
}

function isLiteralDropShadow(node) {
  return node.type === 'Function' && keyword(node.name) === 'drop-shadow'
    && Boolean(find(node, isRadiusOrShadowLiteral))
}

export default stylelint.createPlugin(ruleName, (enabled, tokenFiles) => (root, result) => {
  if (!stylelint.utils.validateOptions(result, ruleName, { actual: enabled, possible: [true] })) {return}

  const file = root.source.input.file
  const report = (node, message) => stylelint.utils.report({ ruleName, result, node, message })
  const rootBlocks = root.nodes.filter(node => node.type === 'rule' && /^:root$/i.test(node.selector.trim()))
  for (const node of rootBlocks.slice(1)) {
    report(node, 'Merge standalone :root declarations into one block.')
  }

  root.walkDecls(node => {
    const prop = keyword(node.prop)
    const custom = prop.startsWith('--')
    const value = parseValue(node.value)
    if (!value && custom) {report(node, `Could not parse token value for ${node.prop}.`)}
    if (frameToken.test(prop) && !isDensityBlock(node.parent, file, tokenFiles.density)) {
      report(node, `Define ${node.prop} in ${tokenFiles.density}.`)
    }
    if (custom && isTokenDefinitionBlock(node.parent, file, tokenFiles)) {return}

    const hasColor = hasLiteral(node.value, { hex: true }) || (value && hasColorLiteral(prop, value))
    const hasShape = value && ((radiusOrShadow.test(prop) && find(value, isRadiusOrShadowLiteral))
      || (prop === 'filter' && find(value, isLiteralDropShadow)))
    if (themeToken.test(prop) || hasColor || hasShape) {
      report(node, `Use a colour, radius, or shadow token for ${node.prop}.`)
    }

    if (hasLiteral(node.value, { lengths: true })
      || (prop === 'font-size' && value && find(value, isFontSizeLiteral))) {
      report(node, `Use a length token for ${node.prop}.`)
    }
  })

  root.walkAtRules(valueAtRules, node => {
    const namedBreakpoint = node.name === 'custom-media' && isDensityFile(file, tokenFiles.density)
      && frameToken.test(node.params.split(/\s+/, 1)[0])
    if (hasLiteral(node.params, { lengths: !namedBreakpoint, hex: true })) {
      report(node, `Use a named token in @${node.name}.`)
    }
  })
})
