document.addEventListener("DOMContentLoaded", () => {
    const loader = document.getElementById("site-loader");
    if (!loader) return;

    // Only show full loader on first visit per session
    const alreadyLoaded = sessionStorage.getItem("cafeRayanLoaded");

    if (alreadyLoaded) {
        loader.classList.add("loader-hidden");
        return;
    }

    window.addEventListener("load", () => {
        setTimeout(() => {
            loader.classList.add("loader-hidden");
            sessionStorage.setItem("cafeRayanLoaded", "true");
        }, 2200);
    });
});
