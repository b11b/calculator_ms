import { autoResizeInputs } from './input-scaling.js'
import { unlockSubmitButton, extractExpression } from './submit-expression.js'
import { clearAll } from './clear-results.js'
import { } from './save-button.js'

function main() {
    autoResizeInputs();
    unlockSubmitButton();
    extractExpression();
    clearAll();
}

main();