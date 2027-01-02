// Pinta la tesis y la formación a partir de content/profile.json
(function () {
    "use strict";

    function setText(id, value) {
        document.getElementById(id).textContent = value;
    }

    function renderThesis(thesis) {
        setText("thesisTitle", thesis.title);
        setText("thesisDescription", thesis.description);
        setText("thesisStatus", thesis.status);
        document.getElementById("tesis").hidden = false;
    }

    function renderExperience(items) {
        const list = document.getElementById("experienceList");
        list.replaceChildren(...items.map(text => {
            const item = document.createElement("li");
            item.textContent = text;
            return item;
        }));
    }

    async function loadProfile() {
        try {
            const response = await fetch("content/profile.json", { cache: "no-cache" });
            if (!response.ok) throw new Error("HTTP " + response.status);
            const profile = await response.json();
            renderThesis(profile.thesis);
            renderExperience(profile.experience);
        } catch (error) {
            console.error("No se pudo cargar el perfil:", error);
            renderExperience(["No se pudo cargar la formación. Recarga la página para intentarlo de nuevo."]);
        }
    }

    loadProfile();
})();
