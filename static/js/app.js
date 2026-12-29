
document.addEventListener("DOMContentLoaded", function () {
    "use strict";

    // Keep homepage content visible and readable.
    document.querySelectorAll(
        ".hero-tag, .hero-content h1, .hero-description, .hero-visual"
    ).forEach(function (element) {
        element.style.opacity = "1";
        element.style.transform = "none";
    });

    // Add a simple visible class to cards.
    document.querySelectorAll(
        ".feature-card, .parking-card"
    ).forEach(function (card) {
        card.classList.add("visible");
    });
});
