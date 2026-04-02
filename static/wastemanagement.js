const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const imagePreviewContainer = document.getElementById('imagePreviewContainer');
const previewGrid = document.getElementById('previewGrid');
const imageCountLabel = document.getElementById('imageCount');
const getLocationBtn = document.getElementById('getLocationBtn');
const locationInfo = document.getElementById('locationInfo');
const reportForm = document.getElementById('reportForm');
const submitBtn = document.getElementById('submitBtn');
const processing = document.getElementById('processing');
const uploadCard = document.getElementById('uploadCard');
const resultCard = document.getElementById('resultCard');
const newReportBtn = document.getElementById('newReportBtn');
const reportCounter = document.getElementById('reportCounter');

let selectedFiles = [];
let locationData = null;

function initCounter() {
    let count = localStorage.getItem('wasteReportCount') || 0;
    localStorage.setItem('wasteReportCount', count);
    reportCounter.textContent = count;
}
initCounter();

function saveReport(reportData) {
    let reports = JSON.parse(localStorage.getItem('reports')) || [];
    reports.push(reportData);
    localStorage.setItem('reports', JSON.stringify(reports));
}

uploadArea.addEventListener('click', () => fileInput.click());

uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('dragover');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('dragover');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
    handleFiles(e.dataTransfer.files);
});

fileInput.addEventListener('change', (e) => {
    handleFiles(e.target.files);
    fileInput.value = '';
});

function handleFiles(files) {
    const validFiles = Array.from(files).filter(file => {
        if (!file.type.startsWith('image/')) return false;
        if (file.size > 10 * 1024 * 1024) {
            alert(`${file.name} is too large. Max size is 10MB.`);
            return false;
        }
        return true;
    });

    selectedFiles = [...selectedFiles, ...validFiles];
    updateImagePreview();
    checkFormValidity();
}

function updateImagePreview() {
    previewGrid.innerHTML = '';
    imageCountLabel.textContent = selectedFiles.length;

    if (selectedFiles.length > 0) {
        imagePreviewContainer.classList.add('active');

        selectedFiles.forEach((file, index) => {
            const reader = new FileReader();
            reader.onload = (e) => {
                const div = document.createElement('div');
                div.className = 'preview-item';
                div.innerHTML = `
                    <img src="${e.target.result}" alt="Preview">
                    <button type="button" class="remove-btn" onclick="removeFile(${index})">×</button>
                `;
                previewGrid.appendChild(div);
            };
            reader.readAsDataURL(file);
        });
    } else {
        imagePreviewContainer.classList.remove('active');
    }
}

window.removeFile = function(index) {
    selectedFiles.splice(index, 1);
    updateImagePreview();
    checkFormValidity();
};

getLocationBtn.addEventListener('click', () => {
    if (!navigator.geolocation) {
        alert('Your browser does not support location services.');
        return;
    }

    getLocationBtn.disabled = true;
    getLocationBtn.textContent = 'Getting Location...';

    navigator.geolocation.getCurrentPosition(
        (position) => {
            locationData = {
                latitude: position.coords.latitude,
                longitude: position.coords.longitude,
                accuracy: position.coords.accuracy
            };

            document.getElementById('latLng').textContent =
                `Latitude: ${locationData.latitude.toFixed(6)} | Longitude: ${locationData.longitude.toFixed(6)}`;
            document.getElementById('accuracy').textContent =
                `Accuracy: ±${Math.round(locationData.accuracy)} meters`;

            locationInfo.classList.add('active');
            getLocationBtn.textContent = '✓ Location Captured';
            getLocationBtn.style.background = '#27ae60';
            checkFormValidity();
        },
        () => {
            alert('Could not get location. Please enable location services.');
            getLocationBtn.disabled = false;
            getLocationBtn.textContent = 'Get Current Location';
        }
    );
});

function checkFormValidity() {
    const allFilled =
        selectedFiles.length > 0 &&
        locationData !== null &&
        document.getElementById('wasteSize').value !== '' &&
        document.getElementById('urgency').value !== '' &&
        document.getElementById('userName').value.trim() !== '' &&
        document.getElementById('userPhone').value.trim() !== '';

    submitBtn.disabled = !allFilled;
}

document.querySelectorAll('#reportForm input, #reportForm select').forEach(input => {
    input.addEventListener('input', checkFormValidity);
    input.addEventListener('change', checkFormValidity);
});

submitBtn.addEventListener('click', async () => {

    processing.classList.add('active');

    try {
        const formData = new FormData();

        selectedFiles.forEach(file => {
            formData.append("images", file);
        });

        formData.append("latitude", locationData.latitude);
        formData.append("longitude", locationData.longitude);
        formData.append("waste_size", document.getElementById('wasteSize').value);
        formData.append("urgency", document.getElementById('urgency').value);
        formData.append("name", document.getElementById('userName').value);
        formData.append("phone", document.getElementById('userPhone').value);

        const response = await fetch("http://127.0.0.1:5000/upload", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        console.log("Backend result:", result); // 🔥 DEBUG

        processing.classList.remove('active');

        uploadCard.style.display = 'none';
        resultCard.classList.add('active');

        document.getElementById('trackingNumber').textContent = result.tracking_number || "N/A";
        document.getElementById('detectedType').textContent = result.type;
        document.getElementById('confidence').textContent = result.confidence + "%";
        document.getElementById('bio').textContent = result.bio;
        document.getElementById('nonbio').textContent = result.non_bio;
        document.getElementById('medical').textContent = result.medical;
        document.getElementById('resultImageCount').textContent = selectedFiles.length;
        document.getElementById('confidenceFill').style.width = result.confidence + "%";


        const priorityMap = {
            'routine': 'Low Priority',
            'medium': 'Medium Priority',
            'high': 'High Priority',
            'critical': 'Critical - Immediate Action'
        };

        document.getElementById('priority').textContent = priorityMap[document.getElementById('urgency').value];

        resultCard.scrollIntoView({ behavior: 'smooth', block: 'start' });

    } catch (error) {
        console.error("Error:", error);

        processing.classList.remove('active');
        alert("Something went wrong. Check backend.");
    }
});

function checkStatus() {
    const tracking = document.getElementById('trackingInput').value;
    const reports = JSON.parse(localStorage.getItem('reports')) || [];
    const found = reports.find(r => r.tracking_number === tracking);

    document.getElementById('statusResult').innerText = found
        ? `Status: ${found.status} | Submitted On: ${found.date}`
        : 'Invalid Tracking Number';
}

newReportBtn.addEventListener('click', () => {
    reportForm.reset();
    selectedFiles = [];
    locationData = null;

    updateImagePreview();
    locationInfo.classList.remove('active');

    getLocationBtn.disabled = false;
    getLocationBtn.textContent = 'Get Current Location';
    getLocationBtn.style.background = '#3498db';

    resultCard.classList.remove('active');
    uploadCard.style.display = 'block';
    window.scrollTo({ top: 0, behavior: 'smooth' });
});