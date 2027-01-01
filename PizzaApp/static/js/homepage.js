// ===== MESSAGE =====
const message = document.querySelector(".message");

if (message) {
    setTimeout(() => {
        message.remove();
    }, 3000);
}


// ===== QUANTITY =====
const s_plus = document.querySelector(".s_plus");
const s_minus = document.querySelector(".s_minus");
const s_input = document.getElementById("quantity");

if (s_plus && s_minus && s_input) {

    s_plus.addEventListener("click", () => {
        s_input.value = Number(s_input.value) + 1;
    });

    s_minus.addEventListener("click", () => {
        let quantity = Number(s_input.value);

        if (quantity > 1) {
            s_input.value = quantity - 1;
        }
    });
}


// ===== BASKET SLIDE =====
const basket = document.querySelector(".open_card");
const openButton = document.querySelector(".checkout");
const closeButton = document.querySelector(".cross");
const overlay = document.querySelector(".layout")

if (basket && openButton && closeButton) {

    // Open basket
    openButton.addEventListener("click", function () {
        basket.classList.add("show");
        overlay.classList.add("show")
        document.body.style.overflow = "hidden";

    });

    // Close basket
    closeButton.addEventListener("click", function () {
        basket.classList.remove("show");
        overlay.classList.remove("show")
        document.body.style.overflow = "";
    });

}



