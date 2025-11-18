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
        const expressionToShow = expression
        fetch('http://127.0.0.1:5004/calculate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                expression: expression
            })
        })
        .then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            if (data.status === "accept" && data.job_id) {
                return pollJobStatus(data.job_id);
            } else {
                throw new Error('Invalid response from server');
            }
        })
        .then(result => {
            showResult(expressionToShow, result);
        })
        .catch(error => {
            console.error('Error:', error);
        });
    });
}

function pollJobStatus(jobId) {
    return new Promise((resolve, reject) => {
        const checkStatus = () => {
            fetch(`http://127.0.0.1:5004/job/${jobId}`)
                .then(response => {
                    if (!response.ok) {
                        throw new Error(`HTTP error! status: ${response.status}`);
                    }
                    return response.json();
                })
                .then(data => {
                    console.log('Job status:', data);
                    
                    if (data.status === "done") {
                        resolve(data.result);
                    } else if (data.status === "accept" || data.status === "processing") {
                        setTimeout(checkStatus, 2000);
                    } else {
                        reject(new Error(`Unexpected job status: ${data.status}`));
                    }
                })
                .catch(error => {
                    reject(error);
                });
        };
        
        checkStatus();
    });
}

function showResult(expression, result) {
    const resultsContainer = document.getElementById('result');
    const template = resultsContainer.querySelector('[data-template="true"]');
    
    const newResult = template.cloneNode(true);
    newResult.removeAttribute('data-template');
    newResult.classList.remove('template');
    
    const span = newResult.querySelector('span');
    span.textContent = `${expression} = ${result}`;
    
    resultsContainer.appendChild(newResult);
    resultsContainer.classList.remove('hidden_divresult');
}