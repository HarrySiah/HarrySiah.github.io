// ============================================================
// Through My Lens - Random Photo Gallery
// ============================================================

// List of available photographs
const photos = [
    "images/gallery/IMG_0888.webp",
    "images/gallery/IMG_0902.webp",
    "images/gallery/IMG_0921.webp",
    "images/gallery/IMG_0948.webp",
    "images/gallery/IMG_0950.webp",
    "images/gallery/IMG_0951.webp",
    "images/gallery/IMG_0998.webp",
    "images/gallery/IMG_1058.webp",
    "images/gallery/IMG_1065.webp",
    "images/gallery/IMG_1067.webp",
    "images/gallery/IMG_1074.webp",
    "images/gallery/IMG_1095.webp",
    "images/gallery/IMG_1101.webp",
    "images/gallery/IMG_1115.webp",
    "images/gallery/IMG_1116.webp",
    "images/gallery/IMG_1120.webp",
    "images/gallery/IMG_1124.webp",
    "images/gallery/IMG_1207.webp",
    "images/gallery/IMG_1265.webp"
];

// Randomly select a photograph
const randomIndex = Math.floor(Math.random() * photos.length);
const selectedPhoto = photos[randomIndex];

// Find the image element
const imageElement = document.getElementById("random-photo");

// Display the selected photograph
if (imageElement) {
    imageElement.src = selectedPhoto;
}