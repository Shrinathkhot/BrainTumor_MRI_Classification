document.addEventListener("DOMContentLoaded", function () {

    const cards = document.querySelectorAll(
        ".image-card, .prediction-card, .disease-card, .result-disclaimer"
    );

    cards.forEach((card, index) => {
        card.style.opacity = "0";

        setTimeout(() => {
            card.style.opacity = "1";
        }, index * 100);
    });

});