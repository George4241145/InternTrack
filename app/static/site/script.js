/* 1. Theme Switcher (Dark & Light Mode with LocalStorage) */
const themeToggleBtn = document.getElementById("themeToggle");

function applySavedTheme() {
  const savedTheme = localStorage.getItem("interntrack_theme");
  if (savedTheme === "light") {
    document.body.classList.add("light-mode");
    if (themeToggleBtn) themeToggleBtn.textContent = "🌙 Dark";
  } else {
    document.body.classList.remove("light-mode");
    if (themeToggleBtn) themeToggleBtn.textContent = "☀ Light";
  }
}

applySavedTheme();

if (themeToggleBtn) {
  themeToggleBtn.addEventListener("click", () => {
    document.body.classList.toggle("light-mode");
    const isLight = document.body.classList.contains("light-mode");
    localStorage.setItem("interntrack_theme", isLight ? "light" : "dark");
    themeToggleBtn.textContent = isLight ? "🌙 Dark" : "☀ Light";
  });
}

/* Mobile Menu */
const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");
if (menuToggle && navLinks) {
  menuToggle.addEventListener("click", () => navLinks.classList.toggle("open"));
}

/* 2. Tracks Data (for tracks.html) */
let tracks = [
  {id:1,title:"Full Stack Development",category:"Development",icon:"⌘",company:"ITI (Information Technology Institute)",duration:"12 Weeks",level:"Beginner",format:"Hybrid",description:"Learn how to build complete web applications, from responsive interfaces to server-side logic and databases.",skills:["HTML, CSS & JavaScript","React / Angular fundamentals","Node.js / .NET Backend APIs","Databases and SQL","Git, GitHub and deployment"],requirements:["Basic computer skills","Interest in web development","A laptop and internet access","No professional experience required"]},
  {id:2,title:"Data Analysis",category:"Data & AI",icon:"▥",company:"NTI (National Telecommunication Institute)",duration:"10 Weeks",level:"Beginner",format:"Online",description:"Turn raw data into meaningful insights using spreadsheets, SQL, Python, and Power BI visualization tools.",skills:["Excel and data cleaning","SQL queries","Python and Pandas","Power BI visualization","Dashboard storytelling"],requirements:["Basic mathematics","Logical thinking","Basic computer skills","Willingness to practice with datasets"]},
  {id:3,title:"AI & Machine Learning",category:"Data & AI",icon:"✧",company:"Microsoft Egypt",duration:"14 Weeks",level:"Intermediate",format:"Online",description:"Explore artificial intelligence, deep learning, and Azure AI services to build practical intelligent models.",skills:["Python for AI","Data preprocessing","Supervised and unsupervised learning","Model evaluation","Azure AI & Neural Networks"],requirements:["Python fundamentals","Basic statistics and algebra","Some programming experience","Curiosity about intelligent systems"]},
  {id:4,title:"Cyber Security",category:"Technology",icon:"⬡",company:"NTI (National Telecommunication Institute)",duration:"12 Weeks",level:"Beginner",format:"Hybrid",description:"Understand network security fundamentals, common vulnerabilities, and SOC practices used to protect digital systems.",skills:["Networking and security basics","Operating system fundamentals","Web security & Penetration testing","Risk awareness","SOC & Incident response"],requirements:["Computer & Network fundamentals","Problem-solving mindset","Interest in information security","Commitment to ethical learning"]},
  {id:5,title:"Cloud Computing & DevOps",category:"Technology",icon:"☁",company:"Amazon Web Services (AWS)",duration:"8 Weeks",level:"Beginner",format:"Online",description:"Discover cloud concepts, core AWS services, containerization, and modern cloud infrastructure.",skills:["Cloud computing architecture","Compute and storage basics","Cloud networking & VPC","Identity and access management","Docker & CI/CD basics"],requirements:["Basic IT knowledge","Comfort using a computer","Interest in cloud technologies","No cloud experience required"]},
  {id:6,title:"UI/UX Design",category:"Development",icon:"◈",company:"Vodafone Intelligent Solutions (_VOIS)",duration:"8 Weeks",level:"Beginner",format:"Hybrid",description:"Learn to understand users, organize information, and design clear and engaging digital experiences.",skills:["User research fundamentals","Personas and user journeys","Wireframing in Figma","Visual design principles","Interactive prototyping"],requirements:["Creative curiosity","Basic computer skills","Attention to detail","No previous design experience required"]}
];

/* 3. Companies Data (for companies.html) */
let companies = [
  {
    id: "nti",
    name: "NTI",
    type: "National Telecommunication Institute",
    initials: "NTI",
    description: "The National Telecommunication Institute (NTI) offers specialized 80-hour and 4-month intensive scholarships in AI, Cloud, Networking, and Data Science.",
    openTracks: [
      { title: "Artificial Intelligence & Machine Learning", duration: "80 Hours · Hybrid", req: "Python basics & CS/AI background" },
      { title: "Data Analysis & Power BI", duration: "6 Weeks · Online", req: "Excel basics & analytical mindset" },
      { title: "Cyber Security & HCIA Cloud", duration: "8 Weeks · Hybrid", req: "Networking fundamentals (CCNA level)" }
    ]
  },
  {
    id: "iti",
    name: "ITI",
    type: "Information Technology Institute",
    initials: "ITI",
    description: "ITI provides intensive summer training and 9-month professional diplomas preparing Egyptian youth for local and global tech markets.",
    openTracks: [
      { title: "Full Stack Web Development (.NET / MERN)", duration: "12 Weeks · Hybrid", req: "OOP, HTML/CSS/JS fundamentals" },
      { title: "UI/UX & Frontend Design", duration: "6 Weeks · Online", req: "Design basics & Figma familiarity" },
      { title: "Mobile App Development (Flutter)", duration: "8 Weeks · Hybrid", req: "Programming fundamentals & Dart" }
    ]
  },
  {
    id: "it-legend",
    name: "IT Legend",
    type: "Software Engineering & Tech Academy",
    initials: "ITL",
    description: "IT Legend empowers aspiring developers with hands-on software engineering bootcamps, clean code practices, and real-world projects.",
    openTracks: [
      { title: "ASP.NET Core & Backend Engineering", duration: "10 Weeks · Online", req: "C# & SQL Server basics" },
      { title: "Frontend Mastery (Angular & TypeScript)", duration: "8 Weeks · Online", req: "HTML5, CSS3 & Modern JavaScript" }
    ]
  },
  {
    id: "pathline",
    name: "Pathline",
    type: "Enterprise Software & Solutions",
    initials: "PL",
    description: "Pathline delivers enterprise digital transformation solutions and offers practical internships for software and QA engineers.",
    openTracks: [
      { title: "Software Quality Assurance & Testing", duration: "8 Weeks · Hybrid", req: "SDLC basics & attention to detail" },
      { title: "Enterprise Web Development", duration: "10 Weeks · On-site", req: "JavaScript, REST APIs & Git" }
    ]
  },
  {
    id: "ada-egypt",
    name: "ADA Egypt",
    type: "Digital Transformation & Data Academy",
    initials: "ADA",
    description: "ADA Egypt specializes in applied data analytics, business intelligence, and modern digital skills training.",
    openTracks: [
      { title: "Business Intelligence & SQL Analytics", duration: "6 Weeks · Online", req: "Basic Excel & logical thinking" },
      { title: "Python for Data Science", duration: "8 Weeks · Hybrid", req: "Basic programming & statistics" }
    ]
  },
  {
    id: "act",
    name: "Advanced Computer Technology (ACT)",
    type: "ICT Systems Integrator",
    initials: "ACT",
    description: "One of Egypt's leading ICT systems integrators providing enterprise infrastructure, cloud, and hospitality tech internships.",
    openTracks: [
      { title: "Enterprise Networking & Infrastructure", duration: "8 Weeks · On-site", req: "CCNA concepts & Windows/Linux basics" },
      { title: "IT Technical Support & Cloud Ops", duration: "6 Weeks · Hybrid", req: "Hardware/OS troubleshooting" }
    ]
  },
  {
    id: "microsoft",
    name: "Microsoft",
    type: "Global Cloud & AI Technology",
    initials: "MS",
    description: "Microsoft Egypt & ATLC offer student ambassador programs, Azure cloud certifications, and AI engineering internships.",
    openTracks: [
      { title: "Microsoft Azure Cloud Fundamentals", duration: "6 Weeks · Online", req: "Basic IT & networking concepts" },
      { title: "Generative AI & Copilot Development", duration: "8 Weeks · Online", req: "Python & API integration basics" }
    ]
  },
  {
    id: "google",
    name: "Google",
    type: "Search, Cloud & AI Innovation",
    initials: "G",
    description: "Through Google Developer Student Clubs and Cloud programs, students gain hands-on experience in Android, Web, and GCP.",
    openTracks: [
      { title: "Google Cloud & Kubernetes Track", duration: "8 Weeks · Online", req: "Linux & containerization basics" },
      { title: "Android Development with Kotlin", duration: "10 Weeks · Online", req: "OOP fundamentals" }
    ]
  },
  {
    id: "amazon",
    name: "Amazon",
    type: "AWS Cloud & E-Commerce Tech",
    initials: "AWS",
    description: "Amazon Egypt and AWS provide software development internships and cloud practitioner training programs.",
    openTracks: [
      { title: "Software Development Engineer (SDE) Intern", duration: "12 Weeks · Hybrid", req: "Data Structures, Algorithms & Problem Solving" },
      { title: "AWS Cloud Solutions Architect Track", duration: "8 Weeks · Online", req: "Basic networking & cloud concepts" }
    ]
  },
  {
    id: "thndr",
    name: "Thndr",
    type: "FinTech & Investment Platform",
    initials: "TH",
    description: "Egypt's leading digital investment platform offering fast-paced internships in mobile engineering, product design, and data.",
    openTracks: [
      { title: "FinTech Data & Product Analytics", duration: "8 Weeks · Hybrid", req: "SQL, Python & strong analytical skills" },
      { title: "Product UI/UX Design Intern", duration: "8 Weeks · Hybrid", req: "Figma portfolio & user research basics" }
    ]
  },
  {
    id: "orange",
    name: "Orange",
    type: "Orange Digital Center (ODC)",
    initials: "OR",
    description: "Orange Digital Center offers free coding schools, FabLab hardware prototyping, and job-ready tech bootcamps.",
    openTracks: [
      { title: "Full Stack JS (React & Node.js)", duration: "10 Weeks · On-site", req: "HTML, CSS, JS basics" },
      { title: "Embedded Systems & IoT", duration: "8 Weeks · On-site", req: "C programming & microcontrollers" }
    ]
  },
  {
    id: "vodafone",
    name: "Vodafone (_VOIS)",
    type: "Telecom & Intelligent Solutions",
    initials: "VF",
    description: "Vodafone Egypt and _VOIS provide summer internships in software engineering, big data, and customer experience tech.",
    openTracks: [
      { title: "Big Data & Data Engineering", duration: "8 Weeks · Hybrid", req: "SQL, Python & database concepts" },
      { title: "Agile Software Engineering", duration: "8 Weeks · Hybrid", req: "Java / Python & Git fundamentals" }
    ]
  },
  {
    id: "banque-misr",
    name: "Banque Misr",
    type: "Digital Banking & FinTech (Rowad)",
    initials: "BM",
    description: "Banque Misr's digital transformation arm trains students in banking cybersecurity, mobile banking apps, and data analytics.",
    openTracks: [
      { title: "Digital Banking & FinTech Systems", duration: "6 Weeks · Hybrid", req: "Business/CS student & tech awareness" },
      { title: "Information Security & Compliance", duration: "6 Weeks · On-site", req: "Cybersecurity fundamentals" }
    ]
  },
  {
    id: "qnb",
    name: "QNB Bank",
    type: "Banking & Financial Technology",
    initials: "QNB",
    description: "QNB offers structured summer training programs in IT infrastructure, financial data analysis, and digital banking operations.",
    openTracks: [
      { title: "IT Banking Operations & Databases", duration: "6 Weeks · On-site", req: "SQL & relational database basics" },
      { title: "Financial Data Analytics", duration: "6 Weeks · Hybrid", req: "Excel, Power BI & statistics" }
    ]
  }
];

/* Load real opportunities and partners from the Flask backend. */
async function loadPlatformData() {
  try {
    const [trackResponse, companyResponse] = await Promise.all([
      fetch("/api/v1/internships"), fetch("/api/v1/companies")
    ]);
    if (trackResponse.ok) {
      const rows = await trackResponse.json();
      tracks = rows.map(x => ({...x, icon: "✦", duration: `${x.duration_days} Days`,
        category: /data|ai|machine learning/i.test(x.title) ? "Data & AI" : (/development|web|software|frontend|backend|ui\/ux/i.test(x.title) ? "Development" : "Technology"),
        level: x.level || "Not specified", format: x.format || "Not specified",
        skills: x.skills || [], requirements: x.requirements?.length ? x.requirements : [x.description]}));
    }
    if (companyResponse.ok) companies = await companyResponse.json();
  } catch (error) { console.error("Could not load platform data", error); }
  if (typeof renderTracks === "function") renderTracks();
  if (typeof renderCompanies === "function") renderCompanies();
}

async function submitApplication(internshipId, file) {
  const tokenResponse = await fetch("/api/v1/csrf");
  if (!tokenResponse.ok) throw new Error("Could not prepare a secure submission. Refresh and try again.");
  const {csrf_token} = await tokenResponse.json();
  const form = new FormData();
  form.append("cv", file);
  const response = await fetch(`/api/v1/apply/${internshipId}`, {
    method: "POST", headers: {"X-CSRFToken": csrf_token}, body: form, credentials: "same-origin"
  });
  const result = await response.json().catch(() => ({}));
  if (response.status === 401) { window.location.href = "/login?next=/site/tracks.html"; return false; }
  if (!response.ok) throw new Error(result.error || "Application could not be submitted.");
  return true;
}

/* 4. Logic for Tracks Page (tracks.html) */
const tracksGrid = document.getElementById("tracksGrid");
const searchInput = document.getElementById("trackSearch");
const trackModal = document.getElementById("trackModal");
let activeTrack = null;
let selectedFile = null;
let activeFilter = "All";

if (tracksGrid) {
  function renderTracks() {
    const term = searchInput.value.trim().toLowerCase();
    const filtered = tracks.filter(track => {
      const matchesFilter = activeFilter === "All" || track.category === activeFilter;
      const matchesSearch = `${track.title} ${track.category} ${track.company}`.toLowerCase().includes(term);
      return matchesFilter && matchesSearch;
    });
    document.getElementById("trackCount").textContent = String(filtered.length).padStart(2, "0");
    if (!filtered.length) {
      tracksGrid.innerHTML = '<div class="empty-state">No tracks found. Try another search.</div>';
      return;
    }
    tracksGrid.innerHTML = filtered.map(track => `
      <article class="track-card">
        <div class="card-top"><span class="track-icon">${track.icon}</span><span class="track-category">${track.category}</span></div>
        <h3>${track.title}</h3>
        <p>${track.description}</p>
        <div class="card-meta"><span>◷ ${track.duration}</span><span>◎ ${track.level}</span></div>
        <button class="card-link" data-track="${track.id}"><span>View requirements & apply</span><span>↗</span></button>
      </article>`).join("");
  }

  function openTrack(trackId) {
    activeTrack = tracks.find(track => track.id === Number(trackId));
    if (!activeTrack) return;
    selectedFile = null;
    document.getElementById("modalIcon").textContent = activeTrack.icon;
    document.getElementById("modalCategory").textContent = activeTrack.category.toUpperCase();
    document.getElementById("modalTitle").textContent = activeTrack.title;
    document.getElementById("modalCompany").textContent = `Training provider: ${activeTrack.company}`;
    document.getElementById("modalDescription").textContent = activeTrack.description;
    document.getElementById("modalDuration").textContent = activeTrack.duration;
    document.getElementById("modalLevel").textContent = activeTrack.level;
    document.getElementById("modalFormat").textContent = activeTrack.format;
    document.getElementById("modalSkills").innerHTML = activeTrack.skills.map(item => `<li>${item}</li>`).join("");
    document.getElementById("modalRequirements").innerHTML = activeTrack.requirements.map(item => `<li>${item}</li>`).join("");
    document.getElementById("cvInput").value = "";
    document.getElementById("fileLabel").textContent = "Choose your CV";
    document.getElementById("fileHint").textContent = "Click to browse files from your device";
    document.getElementById("fileError").textContent = "";
    trackModal.classList.add("show");
    trackModal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  }

  function closeTrackModal() {
    trackModal.classList.remove("show");
    trackModal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  }

  tracksGrid.addEventListener("click", e => {
    const btn = e.target.closest("[data-track]");
    if (btn) openTrack(btn.dataset.track);
  });

  document.getElementById("closeModal").addEventListener("click", closeTrackModal);
  trackModal.addEventListener("click", e => { if (e.target === trackModal) closeTrackModal(); });
  searchInput.addEventListener("input", renderTracks);

  document.getElementById("filterButtons").addEventListener("click", e => {
    const btn = e.target.closest("[data-filter]");
    if (!btn) return;
    activeFilter = btn.dataset.filter;
    document.querySelectorAll(".filter-btn").forEach(item => item.classList.toggle("active", item === btn));
    renderTracks();
  });

  setupCvUpload("cvInput", "fileLabel", "fileHint", "fileError", "applyButton", async (file) => {
    try {
      const ok = await submitApplication(activeTrack.id, file);
      if (ok) { closeTrackModal(); showToast(`Application submitted successfully for ${activeTrack.title}!`); }
    } catch (error) { document.getElementById("fileError").textContent = error.message; }
  });

  renderTracks();
  loadPlatformData().then(() => renderTracks());
}

/* 5. Logic for Companies Page (companies.html) */
const companiesGrid = document.getElementById("companiesGrid");
const companyModal = document.getElementById("companyModal");
let activeCompany = null;
let activeCompanyTrackName = "";
let activeCompanyTrackId = null;

if (companiesGrid) {
  function renderCompanies() {
  document.getElementById("companyCount").textContent = String(companies.length).padStart(2, "0");
  companiesGrid.innerHTML = companies.map(company => `
    <article class="company-card" data-company-id="${company.id}">
      <div class="company-info-left">
        <div class="company-logo">${company.initials}</div>
        <div>
          <strong>${company.name}</strong>
          <small>${company.type}</small>
        </div>
      </div>
      <span class="company-arrow">↗</span>
    </article>`).join("");
  }
  renderCompanies();

  function openCompanyModal(companyId) {
    activeCompany = companies.find(c => String(c.id) === String(companyId));
    if (!activeCompany) return;

    document.getElementById("compModalLogo").textContent = activeCompany.initials;
    document.getElementById("compModalTitle").textContent = activeCompany.name;
    document.getElementById("compModalType").textContent = activeCompany.type;
    document.getElementById("compModalDesc").textContent = activeCompany.description;

    const applyArea = document.getElementById("companyApplyArea");
    applyArea.style.display = "none";
    selectedFile = null;

    const listEl = document.getElementById("compModalTracks");
    listEl.innerHTML = activeCompany.openTracks.map((tr, idx) => `
      <div class="comp-track-item">
        <div>
          <h4>${tr.title}</h4>
          <span>◷ ${tr.duration} &nbsp;·&nbsp; Req: ${tr.req}</span>
        </div>
        <button class="btn btn-primary btn-small" data-apply-idx="${idx}">Apply <span>→</span></button>
      </div>
    `).join("");

    companyModal.classList.add("show");
    companyModal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  }

  function closeCompanyModal() {
    companyModal.classList.remove("show");
    companyModal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  }

  companiesGrid.addEventListener("click", e => {
    const card = e.target.closest("[data-company-id]");
    if (card) openCompanyModal(card.dataset.companyId);
  });

  document.getElementById("compModalTracks").addEventListener("click", e => {
    const btn = e.target.closest("[data-apply-idx]");
    if (!btn || !activeCompany) return;
    const tr = activeCompany.openTracks[Number(btn.dataset.applyIdx)];
    activeCompanyTrackName = tr.title;
    activeCompanyTrackId = tr.id;

    selectedFile = null;
    document.getElementById("compCvInput").value = "";
    document.getElementById("compFileLabel").textContent = "Choose your CV";
    document.getElementById("compFileHint").textContent = "Click to browse files from your device";
    document.getElementById("compFileError").textContent = "";

    document.getElementById("selectedCompTrackTitle").textContent = `Apply for: ${tr.title} (${activeCompany.name})`;
    const applyArea = document.getElementById("companyApplyArea");
    applyArea.style.display = "block";
    applyArea.scrollIntoView({ behavior: "smooth" });
  });

  document.getElementById("closeCompanyModal").addEventListener("click", closeCompanyModal);
  companyModal.addEventListener("click", e => { if (e.target === companyModal) closeCompanyModal(); });

  setupCvUpload("compCvInput", "compFileLabel", "compFileHint", "compFileError", "compApplyButton", async (file) => {
    try {
      const ok = await submitApplication(activeCompanyTrackId, file);
      if (ok) { closeCompanyModal(); showToast(`Application submitted for ${activeCompanyTrackName}!`); }
    } catch (error) { document.getElementById("compFileError").textContent = error.message; }
  });
  loadPlatformData().then(renderCompanies);
}

/* Shared CV Validation & Toast Helper */
function setupCvUpload(inputId, labelId, hintId, errorId, submitBtnId, onSuccess) {
  const inputEl = document.getElementById(inputId);
  const labelEl = document.getElementById(labelId);
  const hintEl = document.getElementById(hintId);
  const errorEl = document.getElementById(errorId);
  const submitBtn = document.getElementById(submitBtnId);

  inputEl.addEventListener("change", e => {
    const file = e.target.files[0];
    errorEl.textContent = "";
    selectedFile = null;
    if (!file) return;
    const allowed = ["pdf", "doc", "docx"];
    const ext = file.name.split(".").pop().toLowerCase();
    if (!allowed.includes(ext)) {
      errorEl.textContent = "Please choose a PDF, DOC, or DOCX file.";
      e.target.value = "";
      return;
    }
    if (file.size > 5 * 1024 * 1024) {
      errorEl.textContent = "File size must be 5 MB or less.";
      e.target.value = "";
      return;
    }
    selectedFile = file;
    labelEl.textContent = file.name;
    hintEl.textContent = `${(file.size / 1024 / 1024).toFixed(2)} MB · Ready to submit`;
  });

  submitBtn.addEventListener("click", () => {
    if (!selectedFile) {
      errorEl.textContent = "Please upload your CV before submitting.";
      return;
    }
    errorEl.textContent = "";
    onSuccess(selectedFile);
  });
}

function showToast(message) {
  const toast = document.getElementById("toast");
  if (!toast) return;
  toast.textContent = message;
  toast.classList.add("show");
  window.setTimeout(() => toast.classList.remove("show"), 4200);
}