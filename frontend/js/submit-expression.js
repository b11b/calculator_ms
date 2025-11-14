export function unlockSubmitButton() {
    const computingSection = document.getElementById('ComputingSection');
    const submitButton = computingSection.querySelector('button');

    computingSection.addEventListener('input', (event) => {
        if (event.target.value.trim() !== ''){
            submitButton.disabled = false;
        }
    })
}

function eraseInputAfterSubmit(callback) {
    const computingSection = document.getElementById('ComputingSection');
    const submitButton = computingSection.querySelector('button');
    const inputField = computingSection.querySelector('input');
    

    submitButton.addEventListener('click', (event) => {
        const expression = inputField.value;
        inputField.value = '';
        submitButton.disabled = true;

        callback(expression);
    });
}

export function extractExpression() {
    eraseInputAfterSubmit((expression) => {
        console.log(expression);
    });
}