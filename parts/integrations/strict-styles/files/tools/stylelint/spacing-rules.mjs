import stylelint from 'stylelint'
import { isDensityBlock, parseValue } from './css-values.mjs'
import { allowsSpacing, definitionPolicy, usePolicy } from './spacing-values.mjs'

const spacingName = /^--(?!(?:.*-)?shadow(?:-|$))(?:(?:px|py|ps|pe|pt|pr|pb|pl)-|(?:.*-)?(?:space|spacing|gutter|inset|gap|pad|padding|margin)(?:-|$))/i
const spacingProperty = /^(?:(?:scroll-)?(?:margin|padding)(?:-(?:top|right|bottom|left|(?:block|inline)(?:-(?:start|end))?))?|inset(?:-(?:block|inline)(?:-(?:start|end))?)?|top|right|bottom|left|(?:grid-)?(?:(?:row|column)-)?gap)$/i
const scaleRule = 'design/spacing-scale'
const useRule = 'design/spacing-tokens-only'

export default [
  stylelint.createPlugin(scaleRule, (enabled, tokenFiles) => (root, result) => {
    if (!stylelint.utils.validateOptions(result, scaleRule, { actual: enabled, possible: [true] })) return

    root.walkDecls(spacingName, node => {
      const value = node.value.trim()
      const parsed = parseValue(value)
      const inDensity = isDensityBlock(node.parent, root.source.input.file, tokenFiles.density)
      if (!inDensity && /^var\(--space-[\w-]+\)$/.test(value)) return
      if (inDensity && parsed && allowsSpacing(parsed, definitionPolicy)) return

      stylelint.utils.report({
        ruleName: scaleRule,
        result,
        node,
        message: inDensity
          ? `Use a spacing ladder step or token expression for ${node.prop}.`
          : `Define ${node.prop} in ${tokenFiles.density} or reference a spacing token.`
      })
    })
  }),
  stylelint.createPlugin(useRule, enabled => (root, result) => {
    if (!stylelint.utils.validateOptions(result, useRule, { actual: enabled, possible: [true] })) return

    root.walkDecls(spacingProperty, node => {
      const parsed = parseValue(node.value)
      if (parsed && allowsSpacing(parsed, usePolicy)) return

      stylelint.utils.report({
        ruleName: useRule,
        result,
        node,
        message: `Use a spacing token, unitless zero, or a CSS spacing keyword for ${node.prop}.`
      })
    })
  })
]
