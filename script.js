window.addEventListener("load", () => {
    const title = document.querySelector("h1");
    const subtitle = document.querySelector("p");
    const buttons = document.querySelector(".portal-buttons");

    title.classList.add("show");
    
    setTimeout(() => {
        subtitle.classList.add("show");
    }, 500);

    setTimeout(() => {
        buttons.classList.add("show");
    }, 1000);
});
