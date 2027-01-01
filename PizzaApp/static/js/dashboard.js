// ADD SIZE

const sizeContainer = document.getElementById("size-container");
const addSizeButton = document.getElementById("add-size");
const emptySizeForm = document.getElementById("empty-size-form");
const sizeTotalForms = document.getElementById("id_sizes-TOTAL_FORMS");

if (addSizeButton) {
    addSizeButton.addEventListener("click", function() {

        let formIndex = Number(sizeTotalForms.value);

        let newForm = emptySizeForm.innerHTML.replace(/__prefix__/g, formIndex);

        sizeContainer.insertAdjacentHTML("beforeend", newForm);

        sizeTotalForms.value = formIndex + 1;

    });
}


// ADD TOPPING

const toppingContainer = document.getElementById("topping-container");
const addToppingButton = document.getElementById("add-topping");
const emptyToppingForm = document.getElementById("empty-topping-form");
const toppingTotalForms = document.getElementById("id_toppings-TOTAL_FORMS");

if (addToppingButton) {
    addToppingButton.addEventListener("click", function() {

        let formIndex = Number(toppingTotalForms.value);

        let newForm = emptyToppingForm.innerHTML.replace(/__prefix__/g, formIndex);

        toppingContainer.insertAdjacentHTML("beforeend", newForm);

        toppingTotalForms.value = formIndex + 1;

    });
}


// REMOVE SIZE OR TOPPING

document.addEventListener("click", function(event) {

    const button = event.target.closest(".remove-btn");

    if (!button) return;

    const row = button.closest(".option-row");

    if (!row) return;

    const deleteCheckbox = row.querySelector('input[name$="-DELETE"]');

    if (!deleteCheckbox) {
        console.error("DELETE checkbox not found!");
        return;
    }

    deleteCheckbox.checked = true;

    row.style.display = "none";

});

// ===== find the fields =====
// ===== Get the fields =====
var pizzaSelect = document.getElementById("id_pizza");
var sizeSelect = document.getElementById("id_size");
var quantityInput = document.getElementById("id_quantity");

// ===== Filter sizes and toppings =====
function showChoices() {

    var pizzaId = pizzaSelect.value;

    // Filter sizes
    for (var option of sizeSelect.options) {

        if (option.value === "") continue;

        if (pizzaId !== "" && option.dataset.pizza === pizzaId) {
            option.hidden = false;
        } else {
            option.hidden = true;
        }
    }

    // Reset selected size
    sizeSelect.value = "";

    // Filter toppings
    var toppingOptions = document.querySelectorAll(".topping-option");

    for (var topping of toppingOptions) {

        if (pizzaId !== "" && topping.dataset.pizza === pizzaId) {
            topping.style.display = "flex";
        } else {
            topping.style.display = "none";
            topping.querySelector("input").checked = false;
        }
    }
}

// ===== Calculate total =====
/* function showTotal() {

    var price = 0;

    // Base pizza price
    if (pizzaSelect.value !== "") {
        price = Number(
            pizzaSelect.options[pizzaSelect.selectedIndex].dataset.price
        );
    }

    // Size extra price
    if (sizeSelect.value !== "") {
        price += Number(
            sizeSelect.options[sizeSelect.selectedIndex].dataset.price
        );
    }

    // Topping prices
    var checkedToppings = document.querySelectorAll(
        ".topping-option input:checked"
    );

    for (var topping of checkedToppings) {
        price += Number(topping.dataset.price);
    }

    // Quantity
    var total = price * Number(quantityInput.value);

    document.getElementById("preview").textContent = total.toFixed(2);
}
 */
// ===== Event listeners =====
pizzaSelect.addEventListener("change", function() {
    showChoices();
    /* showTotal(); */
});

/* sizeSelect.addEventListener("change", showTotal);

quantityInput.addEventListener("input", showTotal);

document.querySelectorAll(".topping-option input").forEach(function(box) {
    box.addEventListener("change", showTotal);
}); */

// ===== Run when page loads =====
showChoices();
/* showTotal(); */