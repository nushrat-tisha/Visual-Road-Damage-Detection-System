let selectedFile = null;
let resultImagePath = "";

/* ============================= ELEMENTS ============================= */
const chooseBtn = document.getElementById("chooseBtn");
const predictBtn = document.getElementById("predictBtn");
const downloadBtn = document.getElementById("downloadBtn");
const dropZone = document.getElementById("dropZone");
const mediaUpload = document.getElementById("mediaUpload");
const loader = document.getElementById("loader");
const message = document.getElementById("message");

/* ============================= CHOOSE A PHOTO ============================= */
chooseBtn.onclick = () => mediaUpload.click();
dropZone.onclick = () => mediaUpload.click();

mediaUpload.onchange = () => {
    handlePhoto(mediaUpload.files[0]);
    mediaUpload.value = "";   // lets the same photo be chosen again
};

/* ============================= DRAG AND DROP ============================= */
dropZone.ondragover = (event) => {
    event.preventDefault();
    dropZone.classList.add("dragging");
};

dropZone.ondragleave = () => dropZone.classList.remove("dragging");

dropZone.ondrop = (event) => {
    event.preventDefault();
    dropZone.classList.remove("dragging");
    handlePhoto(event.dataTransfer.files[0]);
};

/* ============================= PHOTO PREVIEW ============================= */
function handlePhoto(file) {
    if (!file || predictBtn.disabled) return;

    if (!file.type.startsWith("image/")) {
        showMessage("Please choose a photo. Videos and other files are not supported.", "error");
        return;
    }

    // Clear the previous photo's result
    selectedFile = file;
    resultImagePath = "";
    updateCounters({});
    message.classList.add("hidden");

    showPhoto(URL.createObjectURL(file));
}

function showPhoto(path) {
    const img = document.createElement("img");
    img.src = path;
    dropZone.replaceChildren(img);
}

/* ============================= ANALYZE BUTTON ============================= */
predictBtn.onclick = async () => {

    if (!selectedFile) {
        showMessage("Please choose a photo first.", "error");
        return;
    }

    message.classList.add("hidden");
    loader.classList.remove("hidden");
    predictBtn.disabled = true;

    try {
        const formData = new FormData();
        formData.append("file", selectedFile);   // Flask expects the key "file"

        const res = await fetch("/predict_image", {
            method: "POST",
            body: formData
        });

        // A crash in Flask sends back a web page instead of JSON
        const data = await res.json().catch(() => ({}));

        if (!res.ok) {
            showMessage(data.error || "Something went wrong. Check the VS Code terminal for details.", "error");
            return;
        }

        resultImagePath = data.result_image;
        showPhoto(resultImagePath);
        updateCounters(data.counts);
        showAnswer(data.counts);

    } catch (error) {
        showMessage("Could not reach the website server. Is app.py still running?", "error");

    } finally {
        // Always runs, so the page never stays on "Processing"
        loader.classList.add("hidden");
        predictBtn.disabled = false;
    }
};

/* ============================= ANSWER MESSAGE ============================= */
function showAnswer(c) {
    const otherDamage = c.D00 + c.D10 + c.D20 + c.OTHER;

    if (c.D40 > 0) {
        showMessage(`⚠️ ${c.D40} ${c.D40 === 1 ? "pothole" : "potholes"} found`, "found");
    } else if (otherDamage > 0) {
        showMessage("No pothole found, but other road damage was detected", "other");
    } else {
        showMessage("✅ No pothole found", "clear");
    }
}

function showMessage(text, type) {
    message.innerText = text;
    message.className = type;
}

/* ============================= UPDATE COUNTERS ============================= */
function updateCounters(c) {
    for (const code of ["D00", "D10", "D20", "D40", "OTHER"]) {
        document.getElementById(code).innerText = c[code] || 0;
    }
}

/* ============================= DOWNLOAD RESULT PHOTO ============================= */
downloadBtn.onclick = () => {

    if (!resultImagePath) {
        showMessage("Analyze a photo first, then download the result.", "error");
        return;
    }

    const link = document.createElement("a");
    link.href = resultImagePath;
    link.download = "";   // save the photo instead of opening it
    document.body.appendChild(link);
    link.click();
    link.remove();
};
