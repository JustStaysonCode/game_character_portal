(function () {
    const GAMES = {
        dota: [
            { slug: "pudge", name: "Pudge" },
            { slug: "mirana", name: "Mirana" },
            { slug: "hoodwink", name: "Hoodwink" },
        ],
        deadlock: [
            { slug: "abrams", name: "Abrams" },
            { slug: "infernus", name: "Infernus" },
            { slug: "bebop", name: "Bebop" },
        ],
    };

    const path = location.pathname.split("/").pop().replace(".html", "");
    let currentGame = null;

    for (const g in GAMES) {
        if (GAMES[g].some(function (c) { return c.slug === path; })) {
            currentGame = g;
            break;
        }
    }

    if (!currentGame) return;

    const nav = document.createElement("aside");
    nav.className = "character-nav";

    const title = document.createElement("p");
    title.className = "character-nav-title";
    title.textContent = currentGame === "dota" ? "Dota 2" : "Deadlock";
    nav.appendChild(title);

    GAMES[currentGame].forEach(function (c) {
        const a = document.createElement("a");
        a.href = c.slug + ".html";
        a.className = "character-nav-item" + (c.slug === path ? " active" : "");
        a.textContent = c.name;
        nav.appendChild(a);
    });

    document.body.appendChild(nav);
})();