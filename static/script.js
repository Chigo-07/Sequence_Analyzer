const fileInput = document.getElementById("fileInput");
const fileName = document.getElementById("fileName");
const removeFileBtn = document.getElementById("removeFile");
const textarea = document.getElementById("sequenceText");
const dropZone = document.getElementById("dropZone");

function showFile(file) {
    fileName.textContent = file.name;
    removeFileBtn.style.display = "inline-block";

    textarea.value = "";
}

fileInput.addEventListener("change", (e) => {
    const file = e.target.files[0];

    if (file) {
        showFile(file);
    }
});

removeFileBtn.addEventListener("click", () => {
    fileInput.value = "";
    fileName.textContent = "";
    removeFileBtn.style.display = "none";
});

textarea.addEventListener("input", () => {
    if (textarea.value.trim() !== "") {
        fileInput.value = "";
        fileName.textContent = "";
        removeFileBtn.style.display = "none";
    }
});

dropZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropZone.classList.add("dragging");
});

dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("dragging");
});

dropZone.addEventListener("drop", (e) => {
    e.preventDefault();

    dropZone.classList.remove("dragging");

    const file = e.dataTransfer.files[0];

    if (file) {
        fileInput.files = e.dataTransfer.files;
        showFile(file);
    }
});