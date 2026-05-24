/* ======================================================== */
/* BREEDVISION AI - PROFESSIONAL LOGIC ENGINE v2.6          */
/* ======================================================== */

// ========== DOM ELEMENTS ==========
const homeLogo = document.getElementById('homeLogo');
const uploadView = document.getElementById('uploadView');
const resultsView = document.getElementById('resultsView');

// Upload Elements
const dropArea = document.getElementById('dropArea');
const fileInput = document.getElementById('fileInput');
const selectionInfo = document.getElementById('selectionInfo');
const selectedFileName = document.getElementById('selectedFileName');
const removeFileBtn = document.getElementById('removeFile');
const analyzeBtn = document.getElementById('analyzeBtn');

// Results Elements
const backToUpload = document.getElementById('backToUpload');
const mainPreview = document.getElementById('mainPreview');
const heatmapContainer = document.getElementById('heatmapContainer');
const heatmapImage = document.getElementById('heatmapImage');
const toggleHeatmapBtn = document.getElementById('toggleHeatmap');
const downloadBtn = document.getElementById('downloadBtn');

// Info Panel Elements
const loadingState = document.getElementById('loadingState');
const dataState = document.getElementById('dataState');
const errorState = document.getElementById('errorState');
const errorMessage = document.getElementById('errorMessage');
const animalCount = document.getElementById('animalCount');
const detectedList = document.getElementById('detectedList');
const breedDetails = document.getElementById('breedDetails');

// Breed Detail Fields
const resTemperament = document.getElementById('resTemperament');
const resSize = document.getElementById('resSize');
const resLife = document.getElementById('resLife');
const resDescription = document.getElementById('resDescription');
const resCare = document.getElementById('resCare');

// ========== STATE ==========
let selectedFile = null;
let allResults = [];
let currentIndex = -1;

// ========== ENRICHED BREED DATABASE ==========
const BREED_DATABASE = {
  // --- DOGS ---
  "siberian_husky": { name: "Siberian Husky", type: "dog", temperament: "Friendly, Alert, Outgoing", size: "20-23.5 inches", lifeSpan: "12-14 years", origin: "Siberia", description: "The Siberian Husky is a graceful, medium-sized working dog with striking eyes. Bred for sled pulling, they are known for their endurance and social nature.", care: "Requires vigorous daily exercise and regular grooming of their thick double coat. They thrive in active families and cooler climates." },
  "golden_retriever": { name: "Golden Retriever", type: "dog", temperament: "Intelligent, Kind, Trustworthy", size: "21.5-24 inches", lifeSpan: "10-12 years", origin: "Scotland", description: "A gentle and highly intelligent breed, Goldens are excellent family pets and capable working dogs in hunting, search and rescue, and service roles.", care: "Needs moderate daily exercise and frequent brushing. They are highly motivated by praise and social interaction." },
  "german_shepherd": { name: "German Shepherd", type: "dog", temperament: "Confident, Courageous, Smart", size: "22-26 inches", lifeSpan: "7-10 years", origin: "Germany", description: "The German Shepherd is a large, agile, and muscular dog of noble character. They are versatile workers, often used in police and military roles.", care: "Requires consistent mental stimulation and physical activity. Their double coat sheds year-round and needs regular maintenance." },
  "poodle": { name: "Poodle", type: "dog", temperament: "Active, Proud, Very Smart", size: "Varies (Standard/Mini/Toy)", lifeSpan: "10-18 years", origin: "Germany/France", description: "Known for their elegant appearance and exceptional intelligence, Poodles are highly trainable and athletic companions.", care: "Mandatory professional grooming every 4-6 weeks to prevent matting. They need mental challenges to stay engaged." },
  "labrador_retriever": { name: "Labrador Retriever", type: "dog", temperament: "Friendly, Active, Outgoing", size: "21.5-24.5 inches", lifeSpan: "10-12 years", origin: "Canada", description: "The Labrador is a sturdy, friendly, and versatile breed. They are world-class swimmers and dedicated service animals.", care: "Labs have a high appetite and need plenty of exercise to stay fit. They are social dogs that love to be part of family activities." },
  "beagle": { name: "Beagle", type: "dog", temperament: "Friendly, Curious, Merry", size: "13-15 inches", lifeSpan: "10-15 years", origin: "England", description: "A compact scent hound with a friendly and inquisitive nature. Beagles were originally bred for hunting hare and have an excellent sense of smell.", care: "Needs a secure area for exercise as they follow scents easily. Regular ear cleaning is important for this floppy-eared breed." },
  "rottweiler": { name: "Rottweiler", type: "dog", temperament: "Loyal, Loving, Confident Guardian", size: "22-27 inches", lifeSpan: "9-10 years", origin: "Germany", description: "A robust working dog of great strength, Rottweilers are calm, confident, and courageous companions.", care: "Needs firm, consistent training and early socialization. Moderate exercise and regular mental stimulation are essential." },
  "bulldog": { name: "English Bulldog", type: "dog", temperament: "Docile, Willful, Friendly", size: "14-15 inches", lifeSpan: "8-10 years", origin: "England", description: "Recognizable by their heavy wrinkles and flat face, Bulldogs are calm and courageous companions with a unique appearance.", care: "Prone to overheating, so they need a climate-controlled environment. Low exercise requirements but regular walks are good." },
  "boxer": { name: "Boxer", type: "dog", temperament: "Bright, Fun-Loving, Active", size: "21.5-25 inches", lifeSpan: "10-12 years", origin: "Germany", description: "Boxers are energetic and playful dogs with a protective nature. They are known for their 'boxing' behavior with their front paws.", care: "Requires high-intensity daily exercise. They are prone to certain heart conditions, so regular vet checkups are recommended." },
  "pomeranian": { name: "Pomeranian", type: "dog", temperament: "Lively, Bold, Inquisitive", size: "6-7 inches", lifeSpan: "12-16 years", origin: "Germany/Poland", description: "A tiny 'spitz-type' dog with a big personality and a luxurious double coat. They are alert and easily trained.", care: "Requires regular brushing to maintain their fluffy coat. Despite their size, they enjoy short walks and play sessions." },
  "pug": { name: "Pug", type: "dog", temperament: "Charming, Mischievous, Loving", size: "10-13 inches", lifeSpan: "12-15 years", origin: "China", description: "The Pug is a small but muscular dog with a wrinkled face and a curled tail. They are known for being the 'clowns' of the dog world.", care: "Needs careful weight management. Their flat face means they should avoid strenuous exercise in hot or humid weather." },
  "chihuahua": { name: "Chihuahua", type: "dog", temperament: "Charming, Graceful, Sassy", size: "5-8 inches", lifeSpan: "14-16 years", origin: "Mexico", description: "One of the world's smallest dog breeds, Chihuahuas are known for their big hearts and loyal nature towards their owners.", care: "Sensitive to cold; may need a sweater. Requires minimal exercise but loves to play indoors." },
  "doberman": { name: "Doberman Pinscher", type: "dog", temperament: "Loyal, Fearless, Alert", size: "24-28 inches", lifeSpan: "10-12 years", origin: "Germany", description: "A sleek and powerful breed, Dobermans are renowned guardians and loyal companions with a noble appearance.", care: "Requires vigorous exercise and early training. Their short coat needs very little grooming." },

  // --- CATTLE ---
  "holstein_friesian": { name: "Holstein Friesian", type: "cattle", temperament: "Quiet, Responsive, Docile", size: "Large (1500 lbs)", lifeSpan: "5-10 years", origin: "Netherlands", description: "The Holstein is the most recognizable dairy breed, iconic for its black and white markings and world-record milk production.", care: "Requires high-protein nutrition and proper ventilation. Regular hoof care and veterinary checkups are vital for production health." },
  "brahman": { name: "Brahman", type: "cattle", temperament: "Intelligent, Inquisitive, Docile", size: "Large (1000-1600 lbs)", lifeSpan: "12-15 years", origin: "India", description: "Distinctive for the hump on their shoulders and loose skin, Brahmans are uniquely adapted to thrive in hot, humid climates.", care: "Very hardy and resistant to insects and heat. They require minimal intervention but benefit from quality pasture and mineral access." },
  "angus": { name: "Aberdeen Angus", type: "cattle", temperament: "Hardy, Maternal, Adaptable", size: "Medium-Large", lifeSpan: "10-15 years", origin: "Scotland", description: "Renowned for superior meat quality and marbling, Angus cattle are solid black or red and naturally hornless.", care: "Highly adaptable to various grazing conditions. They are efficient foragers and have excellent maternal traits for easy calving." },
  "jersey": { name: "Jersey Cattle", type: "cattle", temperament: "Docile, Curious, Productive", size: "Small-Medium (800-1200 lbs)", lifeSpan: "8-12 years", origin: "Channel Islands", description: "One of the oldest dairy breeds, Jerseys are known for their high butterfat milk and efficient feed conversion.", care: "Requires less space and feed than larger dairy breeds. They are heat tolerant but sensitive to cold weather." },
  "hereford": { name: "Hereford", type: "cattle", temperament: "Docile, Easy to Handle", size: "Large", lifeSpan: "10-15 years", origin: "England", description: "Famous for their red coats and white faces, Herefords are one of the most widely used beef breeds in the world.", care: "Extremely hardy and excellent at converting grass to muscle. Low maintenance and very adaptable to different climates." },
  "charolais": { name: "Charolais", type: "cattle", temperament: "Calm, Muscular", size: "Very Large", lifeSpan: "10-12 years", origin: "France", description: "A large, white-coated beef breed known for its rapid growth and heavy muscling. They are popular for crossbreeding.", care: "Requires quality nutrition to support their large frame and growth rate. Generally docile but their size requires proper handling facilities." },
  "gir": { name: "Gir Cattle", type: "cattle", temperament: "Extremely Docile, Gentle", size: "Medium-Large", lifeSpan: "12-14 years", origin: "India", description: "Known for their rounded foreheads and long, pendulous ears. Gir cattle are highly heat-tolerant and excellent milk producers in tropical areas.", care: "Highly resistant to tropical diseases. They are very social animals and respond well to gentle handling." },
  "sahiwal": { name: "Sahiwal", type: "cattle", temperament: "Docile, Heavy-Set", size: "Medium", lifeSpan: "12-15 years", origin: "Pakistan/India", description: "A premier dairy breed of the Zebu type. They are known for their high milk yield and resistance to heat and parasites.", care: "Needs access to fresh water and salt licks. They are hardy and can survive on moderate quality forage." }
};

// ========== FALLBACK DATA ==========
const GENERIC_INFO = {
  dog: {
    name: "Unknown Dog Breed",
    temperament: "Loyal, Protective, Energetic",
    size: "Varies significantly by breed",
    lifeSpan: "10-15 years on average",
    origin: "Global (Canis lupus familiaris)",
    description: "This specimen has been identified as a dog by our neural network. While a specific breed profile isn't available in our current local database, dogs are known for their loyalty and varied morphological traits.",
    care: "Requires regular exercise, a balanced diet, and periodic veterinary checkups. Socialization and mental stimulation are key to a healthy and happy dog."
  },
  cattle: {
    name: "Unknown Cattle Breed",
    temperament: "Docile, Gregarious, Calm",
    size: "800 - 2000 lbs on average",
    lifeSpan: "15-20 years (biological potential)",
    origin: "Global (Bos taurus / Bos indicus)",
    description: "This animal has been identified as a member of the cattle family. Cattle are ruminants that play a vital role in global agriculture, known for their calm nature and strength.",
    care: "Needs access to fresh pasture or high-quality forage, clean water, and mineral supplements. Proper shelter from extreme weather and regular health monitoring are essential."
  }
};

// ========== UTILITIES ==========
function formatName(raw) {
  if (!raw) return "Unknown Entity";
  return raw.replace(/^n\d+-/, "").replace(/_/g, " ").split(' ').map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(' ');
}

function findBreedInfo(name, type) {
  // Normalize type
  const normalizedType = (type === 'cow' || type === 'cattle') ? 'cattle' : 'dog';
  
  const slug = name.toLowerCase().replace(/\s+/g, "_");
  
  // Exact match with type check
  if (BREED_DATABASE[slug] && BREED_DATABASE[slug].type === normalizedType) return BREED_DATABASE[slug];
  
  // Fuzzy match with type check
  for (let key in BREED_DATABASE) {
    if (slug.includes(key) || key.includes(slug)) {
      if (BREED_DATABASE[key].type === normalizedType) return BREED_DATABASE[key];
    }
  }
  
  // Return Generic Fallback if nothing found
  const fallback = GENERIC_INFO[normalizedType] || GENERIC_INFO.dog;
  return { ...fallback, name: name };
}

function switchView(viewName) {
  uploadView.classList.remove('active');
  resultsView.classList.remove('active');
  if (viewName === 'upload') uploadView.classList.add('active');
  if (viewName === 'results') resultsView.classList.add('active');
}

// ========== EVENT LISTENERS ==========

// Navigation
homeLogo.addEventListener('click', () => location.reload());
backToUpload.addEventListener('click', () => {
  switchView('upload');
  selectedFile = null;
  selectionInfo.style.display = 'none';
  dropArea.style.display = 'block';
  fileInput.value = '';
});

// File Handling
dropArea.addEventListener('click', () => fileInput.click());
fileInput.addEventListener('change', (e) => {
  if (e.target.files.length) handleFile(e.target.files[0]);
});

dropArea.addEventListener('dragover', (e) => {
  e.preventDefault();
  dropArea.style.borderColor = 'var(--bg-accent)';
});

dropArea.addEventListener('dragleave', () => {
  dropArea.style.borderColor = 'var(--border-color)';
});

dropArea.addEventListener('drop', (e) => {
  e.preventDefault();
  if (e.dataTransfer.files.length) handleFile(e.dataTransfer.files[0]);
});

function handleFile(file) {
  if (!file.type.startsWith('image/')) return;
  selectedFile = file;
  selectedFileName.textContent = file.name;
  selectionInfo.style.display = 'flex';
  dropArea.style.display = 'none';
}

removeFileBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  selectedFile = null;
  selectionInfo.style.display = 'none';
  dropArea.style.display = 'block';
  fileInput.value = '';
});

// ========== ANALYSIS PIPELINE ==========
analyzeBtn.addEventListener('click', async () => {
  if (!selectedFile) return;

  switchView('results');
  loadingState.style.display = 'flex';
  dataState.style.display = 'none';
  errorState.style.display = 'none';
  breedDetails.style.display = 'none';
  heatmapContainer.style.display = 'none';
  toggleHeatmapBtn.classList.remove('active');
  toggleHeatmapBtn.querySelector('span').textContent = 'View Heatmap';
  downloadBtn.style.display = 'none';
  detectedList.innerHTML = '';

  const reader = new FileReader();
  reader.onload = (e) => mainPreview.src = e.target.result;
  reader.readAsDataURL(selectedFile);

  const formData = new FormData();
  formData.append('image', selectedFile);

  try {
    const baseUrl = window.location.origin.includes('localhost') || window.location.origin.includes('127.0.0.1') ? '' : 'http://127.0.0.1:5000';
    const response = await fetch(`${baseUrl}/predict-multi-with-heatmaps`, {
      method: 'POST',
      body: formData
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.error || "Inference engine timed out or is offline.");
    }

    const data = await response.json();
    allResults = data.results || [];

    if (allResults.length === 0) {
      throw new Error("No dog or cattle breeds could be identified in this image.");
    }

    const dogs = allResults.filter(r => r.animal === 'dog').length;
    const cattle = allResults.filter(r => r.animal === 'cow' || r.animal === 'cattle').length;
    
    document.getElementById('dogCount').textContent = dogs;
    document.getElementById('cattleCount').textContent = cattle;
    
    document.getElementById('dogCountPill').style.display = dogs > 0 ? 'flex' : 'none';
    document.getElementById('cattleCountPill').style.display = cattle > 0 ? 'flex' : 'none';

    renderResults(allResults);
    loadingState.style.display = 'none';
    dataState.style.display = 'block';
    downloadBtn.style.display = 'flex';

  } catch (error) {
    loadingState.style.display = 'none';
    errorState.style.display = 'block';
    errorMessage.textContent = error.message;
    
    // Customize error state for validation failures
    const errorIcon = errorState.querySelector('i');
    const errorTitle = errorState.querySelector('h3');
    
    if (error.message.includes("Invalid Image")) {
      errorIcon.className = 'fas fa-image-slash';
      errorTitle.textContent = 'Validation Error';
      
      if (error.message.includes("Human detected")) {
        errorMessage.innerHTML = `${error.message}<br><br><small style="color: var(--text-dim)">For accuracy and privacy, please upload images containing only animals.</small>`;
      } else {
        errorMessage.innerHTML = `${error.message}<br><br><small style="color: var(--text-dim)">Try using a clearer photo with better lighting and a more centered subject.</small>`;
      }
    } else {
      errorIcon.className = 'fas fa-exclamation-triangle';
      errorTitle.textContent = 'Analysis Failed';
      errorMessage.textContent = error.message;
    }
    
    downloadBtn.style.display = 'none';
  }
});

function renderResults(results) {
  animalCount.textContent = `${results.length} Found`;
  
  results.forEach((res, i) => {
    const breed = formatName(res.breed);
    const isCattle = res.animal === 'cow' || res.animal === 'cattle';
    const card = document.createElement('div');
    card.className = `animal-card animate__animated animate__fadeInRight`;
    card.style.animationDelay = `${i * 0.1}s`;
    
    card.innerHTML = `
      <div class="card-icon"><i class="fas fa-${isCattle ? 'cow' : 'dog'}"></i></div>
      <div class="card-info">
        <div class="type">${isCattle ? 'CATTLE' : 'DOG'} Entity #${i+1}</div>
        <h4>${breed}</h4>
      </div>
      <div class="confidence-badge">${Math.round(res.confidence)}% Conf.</div>
    `;
    card.addEventListener('click', () => selectResult(i));
    detectedList.appendChild(card);
  });

  selectResult(0);
}

function selectResult(index) {
  currentIndex = index;
  const res = allResults[index];
  const breedName = formatName(res.breed);
  
  document.querySelectorAll('.animal-card').forEach((c, i) => {
    c.classList.toggle('active', i === index);
  });

  if (res.crop) {
    mainPreview.src = 'data:image/jpeg;base64,' + res.crop;
  }

  heatmapContainer.style.display = 'none';
  toggleHeatmapBtn.classList.remove('active');
  toggleHeatmapBtn.querySelector('span').textContent = 'View Heatmap';
  
  if (res.heatmap) {
    heatmapImage.src = 'data:image/jpeg;base64,' + res.heatmap;
  }

  const info = findBreedInfo(breedName, res.animal);
  if (info) {
    breedDetails.style.display = 'block';
    // Smooth transition
    breedDetails.classList.remove('animate__fadeInUp');
    void breedDetails.offsetWidth; 
    breedDetails.classList.add('animate__fadeInUp');
    
    resTemperament.textContent = info.temperament;
    resSize.textContent = info.size;
    resLife.textContent = info.lifeSpan;
    resDescription.textContent = info.description;
    resCare.textContent = info.care;
  }
}

toggleHeatmapBtn.addEventListener('click', () => {
  const res = allResults[currentIndex];
  if (!res || !res.heatmap) return;

  const isShowing = heatmapContainer.style.display === 'block';
  
  if (isShowing) {
    heatmapContainer.style.display = 'none';
    toggleHeatmapBtn.classList.remove('active');
    toggleHeatmapBtn.querySelector('span').textContent = 'View Heatmap';
  } else {
    heatmapContainer.style.display = 'block';
    toggleHeatmapBtn.classList.add('active');
    toggleHeatmapBtn.querySelector('span').textContent = 'Hide Heatmap';
  }
});

// ========== DOWNLOAD LOGIC ==========
downloadBtn.addEventListener('click', () => {
  if (allResults.length === 0) return;

  let report = `BREEDVISION AI - ANALYSIS REPORT\n`;
  report += `=================================\n`;
  report += `Date: ${new Date().toLocaleString()}\n`;
  report += `Total Entities Detected: ${allResults.length}\n\n`;

  allResults.forEach((res, i) => {
    const breedName = formatName(res.breed);
    const info = findBreedInfo(breedName, res.animal);
    
    report += `ENTITY #${i + 1} [${res.animal.toUpperCase()}]\n`;
    report += `---------------------------------\n`;
    report += `Predicted Breed: ${breedName}\n`;
    report += `Confidence: ${Math.round(res.confidence)}%\n`;
    report += `Temperament: ${info.temperament}\n`;
    report += `Typical Size: ${info.size}\n`;
    report += `Life Span: ${info.lifeSpan}\n`;
    report += `Description: ${info.description}\n`;
    report += `Care Guidance: ${info.care}\n\n`;
  });

  report += `=================================\n`;
  report += `Generated by BreedVision AI Intelligence Lab\n`;

  const blob = new Blob([report], { type: 'text/plain' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `breedvision_report_${Date.now()}.txt`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
});