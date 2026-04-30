// Test file upload and prediction
console.log("Testing prediction button...");

const predictBtn = document.getElementById('predictBtn');
const imageInput = document.getElementById('imageInput');
const loader = document.getElementById('loader');
const resultScreen = document.getElementById('resultScreen');

console.log("predictBtn exists:", !!predictBtn);
console.log("imageInput exists:", !!imageInput);

// Log when prediction is called
const originalFetch = window.fetch;
window.fetch = function(...args) {
  console.log("FETCH CALLED:", args[0]);
  return originalFetch.apply(this, args);
};

console.log("Page ready - waiting for upload...");
