document.addEventListener("DOMContentLoaded", () => {
    const links = document.querySelectorAll(".nav-link");

    document.querySelectorAll("form[data-confirm]").forEach((form) => {
        form.addEventListener("submit", (event) => {
            if (!window.confirm(form.dataset.confirm)) {
                event.preventDefault();
            }
        });
    });

    links.forEach((link) => {
        link.addEventListener("click", () => {
            links.forEach((item) => item.classList.remove("active"));
            link.classList.add("active");
        });
    });

    document.querySelectorAll("[data-auto-dismiss]").forEach((flash) => {
        window.setTimeout(() => {
            flash.style.opacity = "0";
            flash.style.transform = "translateY(-4px)";
            window.setTimeout(() => flash.remove(), 180);
        }, 4200);
    });
});
