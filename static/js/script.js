
document.addEventListener("DOMContentLoaded", function () {

    // =================================
    // 1. LIGHT MODE AND DARK MODE
    // =================================

    const themeButtons = document.querySelectorAll("[data-theme-choice]");
    const themeStatus = document.querySelector("#theme-status");

    function applyTheme(theme) {

        document.documentElement.setAttribute("data-theme", theme);

        localStorage.setItem("skillbridge-theme", theme);

        themeButtons.forEach(function (button) {

            const selected = button.dataset.themeChoice === theme;

            button.classList.toggle("active", selected);
            button.setAttribute("aria-pressed", selected ? "true" : "false");

        });

        if (themeStatus) {
            themeStatus.textContent =
                theme === "dark"
                    ? "Dark Mode is active."
                    : "Light Mode is active.";
        }

    }

    const savedTheme = localStorage.getItem("skillbridge-theme") || "light";

    applyTheme(savedTheme);

    themeButtons.forEach(function (button) {

        button.addEventListener("click", function () {
            applyTheme(button.dataset.themeChoice);
        });

    });


    // =================================
    // 2. MOBILE NAVIGATION MENU
    // =================================

    const menuButton = document.querySelector(".menu-toggle");
    const navLinks = document.querySelector(".nav-links");

    if (menuButton && navLinks) {

        menuButton.addEventListener("click", function () {

            navLinks.classList.toggle("active");

            const isOpen = navLinks.classList.contains("active");
            menuButton.setAttribute("aria-expanded", isOpen);

        });

    }


    // =================================
    // 3. FORM VALIDATION
    // =================================

    const forms = document.querySelectorAll("form");

    forms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const requiredFields = form.querySelectorAll("[required]");
            let valid = true;

            requiredFields.forEach(function (field) {

                if (!field.value.trim()) {
                    valid = false;
                    field.style.borderColor = "red";
                } else {
                    field.style.borderColor = "";
                }

            });

            if (!valid) {
                event.preventDefault();
                alert("Please complete all required fields.");
                return;
            }

        });

    });


    // =================================
    // 4. PASSWORD CONFIRMATION
    // =================================

    const password = document.querySelector("#password");
    const confirmPassword = document.querySelector("#confirm_password");

    if (password && confirmPassword) {

        confirmPassword.addEventListener("input", function () {

            if (password.value !== confirmPassword.value) {
                confirmPassword.setCustomValidity("Passwords do not match.");
            } else {
                confirmPassword.setCustomValidity("");
            }

        });

    }


    // =================================
    // 5. EMAIL VALIDATION
    // =================================

    const emailInputs = document.querySelectorAll('input[type="email"]');

    emailInputs.forEach(function (email) {

        email.addEventListener("blur", function () {

            if (email.value && !email.validity.valid) {
                email.setCustomValidity("Please enter a valid email address.");
            } else {
                email.setCustomValidity("");
            }

        });

    });


    // =================================
    // 6. FLASH MESSAGE HANDLING
    // =================================

    const flashMessages = document.querySelectorAll(".alert, .flash-message");

    flashMessages.forEach(function (message) {

        setTimeout(function () {

            message.style.opacity = "0";
            message.style.transition = "opacity 0.5s ease";

            setTimeout(function () {
                message.remove();
            }, 500);

        }, 4000);

    });


    // =================================
    // 7. LOGOUT CONFIRMATION
    // =================================

    const logoutForms = document.querySelectorAll('form[action*="logout"]');

    logoutForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const confirmed = confirm("Are you sure you want to log out?");

            if (!confirmed) {
                event.preventDefault();
            }

        });

    });


    // =================================
    // 8. SMOOTH SCROLLING
    // =================================

    const anchorLinks = document.querySelectorAll('a[href^="#"]');

    anchorLinks.forEach(function (link) {

        link.addEventListener("click", function (event) {

            const targetId = link.getAttribute("href");

            if (targetId.length > 1) {

                const target = document.querySelector(targetId);

                if (target) {

                    event.preventDefault();

                    target.scrollIntoView({
                        behavior: "smooth"
                    });

                }

            }

        });

    });


    // =================================
    // 9. BUTTON INTERACTION
    // =================================

    const buttons = document.querySelectorAll("button");

    buttons.forEach(function (button) {

        button.addEventListener("mouseenter", function () {
            button.style.transition = "0.3s ease";
        });

    });


    console.log("SkillBridge JavaScript loaded successfully!");

});

