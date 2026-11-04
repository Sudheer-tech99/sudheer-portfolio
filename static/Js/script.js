/*
function changeProjectImage(thumbnail) {
    const mainImage = document.getElementById("main-project-image");

    if (!mainImage || !thumbnail) return;

    mainImage.src = thumbnail.src;
    mainImage.alt = thumbnail.alt;

    const thumbnails = document.querySelectorAll(
        ".project-visual.gallery .project-thumbnails img"
    );

    thumbnails.forEach((image) => {
        image.classList.remove("active");
    });

    thumbnail.classList.add("active");
}
*/

document.addEventListener("DOMContentLoaded", () => {
    const mainImage = document.getElementById("mainImage");
    const thumbnails = document.querySelectorAll("[data-gallery-image]");

    const showImage = (thumbnail) => {
        if (!mainImage || !thumbnail) return;
        mainImage.src = thumbnail.src;
        mainImage.alt = thumbnail.alt;
        thumbnails.forEach((image) => {
            const selected = image === thumbnail;
            image.classList.toggle("active", selected);
            image.setAttribute("aria-pressed", String(selected));
        });
    };

    thumbnails.forEach((thumbnail, index) => {
        thumbnail.setAttribute("role", "button");
        thumbnail.setAttribute("aria-label", `Show ${thumbnail.alt}`);
        thumbnail.setAttribute("aria-pressed", String(index === 0));
        thumbnail.classList.toggle("active", index === 0);
        thumbnail.addEventListener("click", () => showImage(thumbnail));
        thumbnail.addEventListener("keydown", (event) => {
            if (event.key === "Enter" || event.key === " ") {
                event.preventDefault();
                showImage(thumbnail);
            }
        });
    });

    const navbar = document.getElementById("portfolioNavbar");
    const toggle = document.querySelector(".navbar-toggler");
    if (navbar && toggle && window.bootstrap?.Collapse) {
        const collapse = window.bootstrap.Collapse.getOrCreateInstance(navbar, { toggle: false });
        navbar.querySelectorAll(".nav-link").forEach((link) => {
            link.addEventListener("click", () => {
                if (window.matchMedia("(max-width: 991.98px)").matches) collapse.hide();
            });
        });
    }
});
