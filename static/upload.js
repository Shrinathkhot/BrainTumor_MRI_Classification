const fileInput = document.getElementById("fileInput");
const uploadBox = document.querySelector(".upload-box");
const uploadIcon = document.getElementById("uploadIcon");
const uploadTitle = document.getElementById("uploadTitle");
const uploadText = document.getElementById("uploadText");
const preview = document.getElementById("preview");
const form = document.getElementById("uploadForm");
const analyzeBtn = document.getElementById("analyzeBtn");

function handleFile(file) {
    if (!file) return;

    const allowedTypes = ["image/jpeg", "image/png"];

    if (!allowedTypes.includes(file.type)) {
        alert("Please upload a JPG, JPEG, or PNG image.");
        return;
    }

    const dataTransfer = new DataTransfer();
    dataTransfer.items.add(file);
    fileInput.files = dataTransfer.files;

    const reader = new FileReader();

    reader.onload = function (e) {
        preview.src = e.target.result;
        preview.classList.add("show");
        uploadIcon.style.display = "none";
        uploadTitle.textContent = file.name;
        uploadText.textContent = "MRI image selected";
    };

    reader.readAsDataURL(file);
}

fileInput.addEventListener("change", function () {
    handleFile(this.files[0]);
});

uploadBox.addEventListener("dragover", function (e) {
    e.preventDefault();
    uploadBox.classList.add("dragging");
});

uploadBox.addEventListener("dragleave", function () {
    uploadBox.classList.remove("dragging");
});

uploadBox.addEventListener("drop", function (e) {
    e.preventDefault();
    uploadBox.classList.remove("dragging");
    handleFile(e.dataTransfer.files[0]);
});

form.addEventListener("submit", function () {
    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analyzing MRI...";
});