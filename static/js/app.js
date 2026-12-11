
document.addEventListener("DOMContentLoaded", function () {

    // 1. Homepage animations
    if (typeof gsap !== "undefined") {
        gsap.from(".hero-tag", {
            opacity: 0,
            y: 25,
            duration: 0.7
        });

        gsap.from(".hero-content h1", {
            opacity: 0,
            y: 40,
            duration: 1,
            delay: 0.2
        });

        gsap.from(".hero-description", {
            opacity: 0,
            y: 20,
            duration: 0.8,
            delay: 0.4
        });

        gsap.from(".hero-visual", {
            opacity: 0,
            x: 50,
            duration: 1,
            delay: 0.3
        });

        gsap.to(".floating-card", {
            y: -12,
            duration: 2,
            repeat: -1,
            yoyo: true,
            ease: "sine.inOut"
        });
    }

    // 2. GPS location
    const gpsButton = document.getElementById("gpsButton");
    const locationInput = document.getElementById("locationInput");
    const locationStatus = document.getElementById("locationStatus");

    if (gpsButton && locationInput && locationStatus) {

        gpsButton.addEventListener("click", function () {

            if (!navigator.geolocation) {
                locationStatus.textContent =
                    "GPS is not supported by your browser.";
                return;
            }

            locationStatus.textContent = "Getting your location...";

            navigator.geolocation.getCurrentPosition(

                function (position) {

                    const latitude = position.coords.latitude;
                    const longitude = position.coords.longitude;

                    locationInput.value =
                        latitude.toFixed(5) + ", " +
                        longitude.toFixed(5);

                    locationStatus.textContent =
                        "GPS captured! Your coordinates are ready.";

                },

                function (error) {

                    locationStatus.textContent =
                        "Location unavailable. Please enter your area manually.";

                },

                {
                    enableHighAccuracy: true,
                    timeout: 10000
                }

            );

        });

    }

    // 3. Feature card animations
    if ("IntersectionObserver" in window) {

        const observer = new IntersectionObserver(
            function (entries) {

                entries.forEach(function (entry) {

                    if (entry.isIntersecting) {

                        entry.target.classList.add("visible");

                        observer.unobserve(entry.target);

                    }

                });

            },
            {
                threshold: 0.15
            }
        );

        document.querySelectorAll(".feature-card").forEach(function (card) {

            observer.observe(card);

        });

    }

});