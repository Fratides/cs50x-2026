const filtroSelect = document.getElementById("filter-description");
const tableBody = document.querySelector(".table-body");
const deleteButton = document.getElementById("delete-btn");
const tableHeaderRow = document.querySelector("table thead tr");

let activeExclusion = false;

if (tableBody && deleteButton) {
    function updateFilter() {
        const currentValue = filtroSelect.value;
        filtroSelect.innerHTML = '<option value="">All descriptions</option>';

        const descriptions = new Set();
        const lines = tableBody.querySelectorAll("tr");

        lines.forEach((line) => {
            const indexDesc = activeExclusion ? 2 : 1;
            const colDesc = line.querySelectorAll("td")[indexDesc];

            if (colDesc) {
                const text = colDesc.textContent.trim();
                if (text !== "" && !descriptions.has(text.toLowerCase())) {
                    descriptions.add(text.toLowerCase());
                    const option = document.createElement("option");
                    option.value = text.toLowerCase();
                    option.textContent = text;
                    filtroSelect.appendChild(option);
                }
            }
        });

        if (descriptions.has(currentValue)) {
            filtroSelect.value = currentValue;
        } else {
            filtroSelect.value = "";
            lines.forEach(line => line.style.display = "");
        }
    }

    // Carrega as descrições no filtro assim que a tabela vem do banco
    updateFilter();

    filtroSelect.addEventListener("change", () => {
        const select = filtroSelect.value;
        const lines = tableBody.querySelectorAll("tr");

        lines.forEach((line) => {
            const indexDesc = activeExclusion ? 2 : 1;
            const columnDescription = line.querySelectorAll("td")[indexDesc];

            if (columnDescription) {
                const descriptionText = columnDescription.textContent.trim().toLowerCase();
                line.style.display = (select === "" || descriptionText === select) ? "" : "none";
            }
        });
    });

    deleteButton.addEventListener("click", async (event) => {
        event.preventDefault();

        if (!activeExclusion) {
            const lines = tableBody.querySelectorAll("tr");
            if (lines.length === 0) return;

            activeExclusion = true;
            deleteButton.textContent = "Apagar";
            deleteButton.style.backgroundColor = "#d9534f";
            deleteButton.style.color = "white";

            if (tableHeaderRow) {
                const thCheck = document.createElement("th");
                thCheck.classList.add("col-check");
                thCheck.textContent = "Select";
                tableHeaderRow.insertBefore(thCheck, tableHeaderRow.firstChild);
            }

            lines.forEach((line) => {
                const tdCheck = document.createElement("td");
                tdCheck.classList.add("col-check");
                tdCheck.innerHTML = '<input type="checkbox" class="delete-check">';
                line.insertBefore(tdCheck, line.firstChild);
            });

        } else {
            const checkboxes = tableBody.querySelectorAll(".delete-check:checked");
            const idsParaApagar = [];

            checkboxes.forEach((box) => {
                const row = box.closest("tr");
                const itemId = row.getAttribute("data-id");
                if (itemId) idsParaApagar.push(itemId);
                row.remove();
            });

            if (idsParaApagar.length > 0) {
                await fetch("/delete", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ ids: idsParaApagar })
                });
            }

            document.querySelectorAll(".col-check").forEach(el => el.remove());

            activeExclusion = false;
            deleteButton.textContent = "✕";
            deleteButton.style.backgroundColor = "";
            deleteButton.style.color = "";

            updateFilter();
        }
    });
}

// Alterna entre Sign In e Sign Up
const loginBox = document.getElementById("login-box");
const registerBox = document.getElementById("register-box");

if (loginBox && registerBox) {
    window.alternarTela = function () {
        const loginMsg = document.getElementById("login-msg");
        const regMsg = document.getElementById("reg-msg");
        if (loginMsg) loginMsg.textContent = "";
        if (regMsg) regMsg.textContent = "";

        if (loginBox.style.display === "none") {
            loginBox.style.display = "block";
            registerBox.style.display = "none";
        } else {
            loginBox.style.display = "none";
            registerBox.style.display = "block";
        }
    };
}

function sair() {
    window.location.href = "/logout";
}
