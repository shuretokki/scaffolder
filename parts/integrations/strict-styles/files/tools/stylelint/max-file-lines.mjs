import stylelint from 'stylelint'

export const MAX_FILE_LINES_DEFAULT = 400
const ruleName = 'design/max-file-lines'
/** @param {unknown} value */
const isPositiveInteger = value => typeof value === 'number' && Number.isSafeInteger(value) && value > 0
const messages = {
  /**
   * @param {number} max
   * @param {number} count
   */
  expected: (max, count) => `Reduce file length to ${max} lines or fewer (found ${count}).`
}

/** @type {import('stylelint').RuleBase<number>} */
const maxFileLines = maxLines => (root, result) => {
  if (!stylelint.utils.validateOptions(result, ruleName, { actual: maxLines, possible: [isPositiveInteger] })) {
    return
  }

  if (result.root.type === 'document' && result.root.first !== root) {
    return
  }
  const input = root.source?.input
  const source = input?.document ?? input?.css
  const lineCount = source ? source.split(/\r\n?|\n/).length - Number(/[\r\n]$/.test(source)) : 0
  if (lineCount <= maxLines) {
    return
  }

  const firstExcessLine = { line: maxLines + 1, column: 1 }
  stylelint.utils.report({
    ruleName,
    result,
    node: root,
    start: firstExcessLine,
    end: firstExcessLine,
    message: messages.expected(maxLines, lineCount)
  })
}

export default stylelint.createPlugin(ruleName, Object.assign(maxFileLines, { ruleName, messages }))
