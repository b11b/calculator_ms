export function autoResizeInputs() {
    document.addEventListener("input", function(event) {
        if (event.target.classList.contains("input-fields")) {
            resizeInput(event.target);
        }
    });
}

function resizeInput(input) {
    input.style.width = "1px";
    input.style.width = (input.scrollWidth + 2) + "px";
}