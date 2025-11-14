import { autoResizeInputs } from './input-scaling.js'
import { unlockSubmitButton, extractExpression } from './submit-expression.js'

function main() {
    autoResizeInputs();
    unlockSubmitButton();
    extractExpression();
}

main();