
# Create the updated HTML frontend that connects to Flask backend

frontend_html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Multi Resume Analyzer - Real Skill Matching</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        *{margin:0;padding:0;box-sizing:border-box}
        :root{
            --primary:#667eea;
            --primary-dark:#764ba2;
            --secondary:#218D99;
            --success:#10b981;
            --warning:#f59e0b;
            --danger:#ef4444;
            --light:#f3f4f6;
            --white:#ffffff;
        }
        body{
            font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
            background:linear-gradient(135deg,var(--primary) 0%,var(--primary-dark) 100%);
            min-height:100vh;
            color:#333;
            padding:20px;
        }
        .container{max-width:1300px;margin:0 auto}
        .header{
            background:var(--white);
            padding:1.7rem 2rem;
            border-radius:12px;
            box-shadow:0 10px 30px rgba(0,0,0,0.12);
            margin-bottom:1.8rem;
            text-align:center;
        }
        .header h1{color:var(--secondary);font-size:2.2rem;margin-bottom:.4rem}
        .header p{color:#555;font-size:.95rem}
        .main-grid{
            display:grid;
            grid-template-columns:1.1fr 1.4fr;
            gap:1.8rem;
            margin-bottom:2rem;
        }
        .panel{
            background:var(--white);
            padding:1.7rem;
            border-radius:12px;
            box-shadow:0 10px 30px rgba(0,0,0,0.12);
        }
        .panel h2{
            font-size:1.1rem;
            color:var(--secondary);
            margin-bottom:1rem;
            border-bottom:2px solid var(--light);
            padding-bottom:.5rem;
        }
        .config-section{margin-bottom:1.3rem}
        .config-section h3{
            font-size:.95rem;
            color:#333;
            margin-bottom:.3rem;
        }
        .skill-input{
            display:flex;
            gap:.4rem;
            margin-bottom:.45rem;
        }
        .skill-input input{
            flex:1;
            padding:.45rem .55rem;
            border-radius:6px;
            border:1px solid #ddd;
            font-size:.85rem;
        }
        .skill-input button{
            padding:.45rem .8rem;
            border-radius:6px;
            border:none;
            background:var(--danger);
            color:#fff;
            font-size:.8rem;
            cursor:pointer;
        }
        .skill-input button:hover{background:#dc2626}
        .skill-list{min-height:32px}
        .skill-badge{
            display:inline-block;
            background:var(--primary);
            color:#fff;
            padding:.3rem .7rem;
            border-radius:999px;
            margin:.16rem;
            font-size:.78rem;
        }
        .skill-badge .remove{
            margin-left:.35rem;
            font-weight:bold;
            cursor:pointer;
        }
        .hint{font-size:.75rem;color:#888;margin-top:.1rem}
        .upload-area{
            border:2px dashed var(--primary);
            border-radius:10px;
            padding:1.7rem 1.2rem;
            text-align:center;
            background:#f9fafb;
            cursor:pointer;
            transition:.25s;
        }
        .upload-area:hover{
            border-color:var(--secondary);
            background:#eef2ff;
        }
        .upload-area.dragover{
            border-color:var(--secondary);
            background:#e0e7ff;
        }
        .upload-area h3{color:var(--secondary);margin-bottom:.3rem}
        .upload-area p{font-size:.8rem;color:#666}
        #fileInput{display:none}
        .file-list{margin-top:1rem}
        .file-item{
            display:flex;
            justify-content:space-between;
            align-items:center;
            background:var(--light);
            padding:.6rem .9rem;
            border-radius:8px;
            font-size:.85rem;
            margin-bottom:.35rem;
        }
        .file-item button{
            border:none;
            padding:.35rem .75rem;
            border-radius:6px;
            font-size:.75rem;
            background:var(--danger);
            color:#fff;
            cursor:pointer;
        }
        .file-item button:hover{background:#dc2626}
        .btn-row{
            display:flex;
            gap:.6rem;
            margin-top:1.1rem;
        }
        .btn{
            flex:1;
            border:none;
            border-radius:8px;
            padding:.8rem 1rem;
            font-size:.9rem;
            font-weight:600;
            cursor:pointer;
            transition:.25s;
        }
        .btn-primary{
            background:var(--primary);
            color:#fff;
        }
        .btn-primary:hover{
            background:#5568d3;
            box-shadow:0 8px 20px rgba(102,126,234,0.4);
            transform:translateY(-1px);
        }
        .btn-primary:disabled{
            background:#999;
            cursor:not-allowed;
        }
        .btn-secondary{
            background:var(--light);
            color:var(--secondary);
            border:1px solid var(--secondary);
        }
        .btn-secondary:hover{
            background:var(--secondary);
            color:#fff;
        }
        .weights{
            display:grid;
            grid-template-columns:repeat(2,minmax(0,1fr));
            gap:.8rem;
            margin-top:.6rem;
        }
        .weight-box label{
            font-size:.8rem;
            font-weight:500;
            color:#333;
        }
        .weight-box input{
            margin-top:.2rem;
            width:70px;
            padding:.35rem;
            border-radius:6px;
            border:1px solid #ddd;
            font-size:.8rem;
            text-align:center;
        }
        .results{
            background:var(--white);
            padding:1.7rem;
            border-radius:12px;
            box-shadow:0 10px 30px rgba(0,0,0,0.12);
            margin-bottom:1rem;
        }
        .results.hidden{display:none}
        .loading{
            text-align:center;
            padding:2rem;
            color:var(--secondary);
        }
        .spinner{
            border:4px solid var(--light);
            border-top:4px solid var(--primary);
            border-radius:50%;
            width:40px;
            height:40px;
            animation:spin 1s linear infinite;
            margin:0 auto 1rem;
        }
        @keyframes spin{
            0%{transform:rotate(0deg)}
            100%{transform:rotate(360deg)}
        }
        .results-header{
            display:flex;
            justify-content:space-between;
            align-items:center;
            border-bottom:2px solid var(--light);
            padding-bottom:.6rem;
            margin-bottom:1rem;
        }
        .results-header h2{
            font-size:1.1rem;
            color:var(--secondary);
        }
        .results-header select{
            padding:.35rem .7rem;
            border-radius:6px;
            border:1px solid #ddd;
            font-size:.8rem;
        }
        .stats-grid{
            display:grid;
            grid-template-columns:repeat(4,minmax(0,1fr));
            gap:.7rem;
            margin-bottom:1.2rem;
        }
        .stat-box{
            background:var(--light);
            border-radius:8px;
            padding:.7rem .8rem;
            text-align:center;
        }
        .stat-value{font-size:1.1rem;font-weight:700;color:var(--secondary)}
        .stat-label{font-size:.75rem;color:#666;margin-top:.15rem}
        .view-toggle{
            display:flex;
            gap:.5rem;
            margin-bottom:1rem;
        }
        .view-btn{
            padding:.4rem .9rem;
            border-radius:6px;
            border:1px solid #ddd;
            background:#fff;
            font-size:.8rem;
            cursor:pointer;
        }
        .view-btn.active{
            background:var(--primary);
            color:#fff;
            border-color:var(--primary);
        }
        .view-section.hidden{display:none}
        .card{
            background:var(--light);
            border-radius:10px;
            border-left:5px solid var(--primary);
            padding:1rem .9rem;
            margin-bottom:.9rem;
            transition:.2s;
        }
        .card.high{border-left-color:var(--success)}
        .card.medium{border-left-color:var(--warning)}
        .card.low{border-left-color:var(--danger)}
        .card:hover{
            box-shadow:0 8px 20px rgba(0,0,0,0.12);
            transform:translateX(3px);
        }
        .card-header{
            display:flex;
            justify-content:space-between;
            align-items:flex-start;
            margin-bottom:.7rem;
        }
        .resume-name{font-weight:600;font-size:.95rem}
        .score-circle{
            width:60px;height:60px;border-radius:50%;
            display:flex;align-items:center;justify-content:center;
            font-size:1.05rem;font-weight:700;color:#fff;margin:0 auto;
        }
        .score-circle.high{background:var(--success)}
        .score-circle.medium{background:var(--warning)}
        .score-circle.low{background:var(--danger)}
        .score-label{font-size:.7rem;color:#666;text-align:center;margin-top:.2rem}
        .score-grid{
            display:grid;
            grid-template-columns:repeat(2,minmax(0,1fr));
            gap:.5rem;
            margin-bottom:.7rem;
        }
        .score-item{
            background:#fff;
            border-radius:8px;
            padding:.5rem .55rem;
        }
        .score-item-label{
            font-size:.7rem;
            text-transform:uppercase;
            color:#777;
        }
        .score-item-value{
            font-size:.95rem;
            font-weight:700;
            color:var(--secondary);
            margin-top:.1rem;
        }
        .progress-bar{
            width:100%;height:5px;border-radius:999px;
            background:#e5e7eb;margin-top:.25rem;overflow:hidden;
        }
        .progress-fill{
            height:100%;background:var(--primary);transition:width .25s;
        }
        .skills-block{margin-top:.5rem}
        .skills-block h4{
            font-size:.8rem;
            color:#333;
            margin-bottom:.25rem;
        }
        .skill-tag{
            display:inline-block;
            border-radius:999px;
            padding:.25rem .55rem;
            font-size:.72rem;
            margin:.12rem;
        }
        .skill-found{background:#d1fae5;color:#065f46}
        .skill-missing{background:#fee2e2;color:#7f1d1d}
        table{
            width:100%;
            border-collapse:collapse;
            font-size:.8rem;
        }
        th,td{
            padding:.5rem .45rem;
            border-bottom:1px solid #eee;
            text-align:left;
        }
        th{
            background:var(--light);
            color:var(--secondary);
            font-weight:600;
        }
        tr:hover{background:#fafafa}
        .rank-badge{
            display:inline-block;
            border-radius:999px;
            padding:.18rem .6rem;
            font-size:.72rem;
            color:#fff;
            background:var(--primary);
            font-weight:600;
        }
        .rank-badge.first{background:#fbbf24}
        .rank-badge.second{background:#9ca3af}
        .rank-badge.third{background:#d97706}
        .error{
            background:#fee2e2;
            color:#7f1d1d;
            padding:1rem;
            border-radius:8px;
            margin-top:1rem;
        }
        @media(max-width:980px){
            .main-grid{grid-template-columns:1fr}
            .stats-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
        }
        @media(max-width:640px){
            .stats-grid{grid-template-columns:1fr}
            .score-grid{grid-template-columns:1fr}
        }
    </style>
</head>
<body>
<div class="container">
    <div class="header">
        <h1>🔍 Multi-Resume Analyzer</h1>
        <p>Real skill extraction & matching from actual resume files (PDF, DOCX, TXT)</p>
    </div>

    <div class="main-grid">
        <!-- LEFT: Required skills config -->
        <div class="panel">
            <h2>Required Skills Configuration</h2>

            <div class="config-section">
                <h3>Languages</h3>
                <div class="skill-input">
                    <input id="langInput" placeholder="e.g., Python">
                    <button onclick="addSkill('languages')">Add</button>
                </div>
                <div id="languages" class="skill-list"></div>
                <div class="hint">Default: Python, C, JavaScript, Kotlin</div>
            </div>

            <div class="config-section">
                <h3>Frameworks</h3>
                <div class="skill-input">
                    <input id="frameworkInput" placeholder="e.g., React">
                    <button onclick="addSkill('frameworks')">Add</button>
                </div>
                <div id="frameworks" class="skill-list"></div>
                <div class="hint">Default: Angular, Node.js, Express.js, React</div>
            </div>

            <div class="config-section">
                <h3>Databases</h3>
                <div class="skill-input">
                    <input id="dbInput" placeholder="e.g., SQL">
                    <button onclick="addSkill('databases')">Add</button>
                </div>
                <div id="databases" class="skill-list"></div>
                <div class="hint">Default: SQL, MongoDB</div>
            </div>

            <div class="config-section">
                <h3>Tools</h3>
                <div class="skill-input">
                    <input id="toolInput" placeholder="e.g., Git">
                    <button onclick="addSkill('tools')">Add</button>
                </div>
                <div id="tools" class="skill-list"></div>
                <div class="hint">Default: Git, GitHub, Docker, Kubernetes</div>
            </div>

            <div class="config-section">
                <h3>Soft Skills (Optional)</h3>
                <div class="skill-input">
                    <input id="softInput" placeholder="e.g., Problem-Solving">
                    <button onclick="addSkill('softskills')">Add</button>
                </div>
                <div id="softskills" class="skill-list"></div>
                <div class="hint">Default: Problem-Solving, Teamwork, Decision-making, Adaptability, Quick Learning</div>
            </div>

            <div class="config-section">
                <h3>Scoring Weights</h3>
                <div class="weights">
                    <div class="weight-box">
                        <label>Required Skills %</label><br>
                        <input type="number" id="reqWeight" value="70" min="0" max="100" onchange="normalizeWeights()">
                    </div>
                    <div class="weight-box">
                        <label>Soft Skills %</label><br>
                        <input type="number" id="softWeight" value="30" min="0" max="100" onchange="normalizeWeights()">
                    </div>
                </div>
                <div class="hint">Total will be normalized to 100% automatically.</div>
            </div>

            <button class="btn btn-secondary" style="width:100%;margin-top:.6rem" onclick="resetConfig()">Reset to Defaults</button>
        </div>

        <!-- RIGHT: Upload & actions -->
        <div class="panel">
            <h2>Upload Multiple Resumes</h2>
            <div id="uploadArea" class="upload-area" onclick="fileInput.click()">
                <h3>📁 Drop files here or click to browse</h3>
                <p>Multiple resumes supported (PDF / DOCX / TXT)</p>
                <p style="font-size:.7rem;color:#999;margin-top:.3rem">The backend will extract actual text from files</p>
            </div>
            <input id="fileInput" type="file" multiple accept=".pdf,.docx,.txt">

            <div id="fileList" class="file-list"></div>

            <div class="btn-row">
                <button class="btn btn-primary" id="analyzeBtn" onclick="analyzeResumes()">🔍 Analyze Resumes</button>
                <button class="btn btn-secondary" onclick="clearFiles()">Clear</button>
            </div>
        </div>
    </div>

    <!-- RESULTS -->
    <div id="results" class="results hidden">
        <div id="loading" class="loading hidden">
            <div class="spinner"></div>
            <p>Analyzing resumes... Please wait</p>
        </div>

        <div id="resultsContent" class="hidden">
            <div class="results-header">
                <h2>📊 Analysis Results</h2>
                <select id="sortBy" onchange="updateViews()">
                    <option value="overall">Sort by Overall Score</option>
                    <option value="required">Sort by Required Skills Match</option>
                    <option value="soft">Sort by Soft Skills Match</option>
                    <option value="name">Sort by Name (A–Z)</option>
                </select>
            </div>

            <div id="stats" class="stats-grid"></div>

            <div class="view-toggle">
                <button class="view-btn active" onclick="switchView(event,'cards')">Card View</button>
                <button class="view-btn" onclick="switchView(event,'table')">Comparison Table</button>
            </div>

            <div id="cardsView" class="view-section">
                <div id="cardsContainer"></div>
            </div>

            <div id="tableView" class="view-section hidden">
                <table>
                    <thead>
                    <tr>
                        <th>Rank</th>
                        <th>Resume</th>
                        <th>Overall</th>
                        <th>Required Skills</th>
                        <th>Soft Skills</th>
                    </tr>
                    </thead>
                    <tbody id="tableBody"></tbody>
                </table>
            </div>
        </div>

        <div id="errorContainer"></div>
    </div>
</div>

<script>
    const defaultConfig = {
        languages:['Python','C','JavaScript','Kotlin'],
        frameworks:['Angular','Node.js','Express.js','React'],
        databases:['SQL','MongoDB'],
        tools:['Git','GitHub','Docker','Kubernetes'],
        softskills:['Problem-Solving','Teamwork','Decision-making','Adaptability','Quick Learning'],
        reqWeight:70,
        softWeight:30
    };

    let files = [];
    let results = [];

    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');

    // Init defaults
    window.addEventListener('load', () => {
        resetConfig();
        setupDragDrop();
    });

    function setupDragDrop(){
        uploadArea.addEventListener('dragover', e=>{
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });
        uploadArea.addEventListener('dragleave', ()=>{
            uploadArea.classList.remove('dragover');
        });
        uploadArea.addEventListener('drop', e=>{
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            handleFiles(e.dataTransfer.files);
        });
        fileInput.addEventListener('change', e=>handleFiles(e.target.files));
    }

    function addSkill(category){
        let inputId;
        if(category==='languages')inputId='langInput';
        else if(category==='frameworks')inputId='frameworkInput';
        else if(category==='databases')inputId='dbInput';
        else if(category==='tools')inputId='toolInput';
        else if(category==='softskills')inputId='softInput';
        const input=document.getElementById(inputId);
        const val=input.value.trim();
        if(!val)return;
        const list=document.getElementById(category);
        const span=document.createElement('span');
        span.className='skill-badge';
        span.innerHTML=val+' <span class="remove" onclick="this.parentElement.remove()">×</span>';
        list.appendChild(span);
        input.value='';
    }

    function getSkillsFromDOM(){
        const getList = id =>
            Array.from(document.querySelectorAll('#'+id+' .skill-badge'))
                .map(el=>el.firstChild.textContent.trim());
        return {
            languages:getList('languages'),
            frameworks:getList('frameworks'),
            databases:getList('databases'),
            tools:getList('tools'),
            softskills:getList('softskills')
        };
    }

    function resetConfig(){
        ['languages','frameworks','databases','tools','softskills'].forEach(id=>{
            document.getElementById(id).innerHTML='';
        });
        const addDefaults = (id,arr)=>{
            const container=document.getElementById(id);
            arr.forEach(skill=>{
                const span=document.createElement('span');
                span.className='skill-badge';
                span.innerHTML=skill+' <span class="remove" onclick="this.parentElement.remove()">×</span>';
                container.appendChild(span);
            });
        };
        addDefaults('languages',defaultConfig.languages);
        addDefaults('frameworks',defaultConfig.frameworks);
        addDefaults('databases',defaultConfig.databases);
        addDefaults('tools',defaultConfig.tools);
        addDefaults('softskills',defaultConfig.softskills);
        document.getElementById('reqWeight').value=defaultConfig.reqWeight;
        document.getElementById('softWeight').value=defaultConfig.softWeight;
    }

    function normalizeWeights(){
        let req=parseInt(document.getElementById('reqWeight').value)||0;
        let soft=parseInt(document.getElementById('softWeight').value)||0;
        const total=req+soft;
        if(total===0){
            document.getElementById('reqWeight').value=70;
            document.getElementById('softWeight').value=30;
            return;
        }
        document.getElementById('reqWeight').value=Math.round(req/total*100);
        document.getElementById('softWeight').value=Math.round(soft/total*100);
    }

    function handleFiles(fileList){
        files = Array.from(fileList);
        renderFileList();
    }

    function renderFileList(){
        const list=document.getElementById('fileList');
        list.innerHTML='';
        files.forEach((f,i)=>{
            const div=document.createElement('div');
            div.className='file-item';
            div.innerHTML=`<span>📄 ${f.name}</span>
                           <button onclick="removeFile(${i})">Remove</button>`;
            list.appendChild(div);
        });
    }

    function removeFile(idx){
        files.splice(idx,1);
        renderFileList();
    }

    function clearFiles(){
        files=[];
        fileInput.value='';
        renderFileList();
        document.getElementById('results').classList.add('hidden');
    }

    async function analyzeResumes(){
        if(files.length===0){
            alert('Please upload at least one resume file.');
            return;
        }

        const skills=getSkillsFromDOM();
        const reqWeight=parseInt(document.getElementById('reqWeight').value)||70;
        const softWeight=parseInt(document.getElementById('softWeight').value)||30;

        // Show loading
        document.getElementById('results').classList.remove('hidden');
        document.getElementById('loading').classList.remove('hidden');
        document.getElementById('resultsContent').classList.add('hidden');
        document.getElementById('errorContainer').innerHTML='';

        // Prepare form data
        const formData = new FormData();
        files.forEach(file => {
            formData.append('files', file);
        });

        // Send skills as JSON in a field
        const skillsData = {
            ...skills,
            reqWeight: reqWeight,
            softWeight: softWeight
        };

        try {
            // Send to backend
            const response = await fetch('/api/analyze', {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Skills-Data': JSON.stringify(skillsData)
                }
            });

            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            const data = await response.json();

            if (data.error) {
                document.getElementById('errorContainer').innerHTML = 
                    '<div class="error">Error: ' + data.error + '</div>';
                document.getElementById('loading').classList.add('hidden');
                return;
            }

            results = data.results;

            document.getElementById('loading').classList.add('hidden');
            document.getElementById('resultsContent').classList.remove('hidden');
            updateViews();

        } catch (error) {
            console.error('Error:', error);
            document.getElementById('errorContainer').innerHTML = 
                '<div class="error">Error analyzing resumes: ' + error.message + 
                '<br><small>Make sure the Flask backend is running on http://localhost:5000</small></div>';
            document.getElementById('loading').classList.add('hidden');
        }
    }

    function updateViews(){
        if(results.length===0) return;
        const sortBy=document.getElementById('sortBy').value;
        let sorted=[...results];
        if(sortBy==='overall') sorted.sort((a,b)=>b.overallScore-a.overallScore);
        else if(sortBy==='required') sorted.sort((a,b)=>b.requiredScore-a.requiredScore);
        else if(sortBy==='soft') sorted.sort((a,b)=>b.softScore-a.softScore);
        else if(sortBy==='name') sorted.sort((a,b)=>a.filename.localeCompare(b.filename));

        renderStats(sorted);
        renderCards(sorted);
        renderTable(sorted);
    }

    function renderStats(list){
        const stats=document.getElementById('stats');
        const n=list.length;
        const avgReq=Math.round(list.reduce((s,r)=>s+(r.requiredScore||0),0)/n);
        const avgSoft=Math.round(list.reduce((s,r)=>s+(r.softScore||0),0)/n);
        const avgOverall=Math.round(list.reduce((s,r)=>s+(r.overallScore||0),0)/n);
        stats.innerHTML = `
          <div class="stat-box">
            <div class="stat-value">${n}</div>
            <div class="stat-label">Resumes Analyzed</div>
          </div>
          <div class="stat-box">
            <div class="stat-value">${avgReq}%</div>
            <div class="stat-label">Avg Required Skills</div>
          </div>
          <div class="stat-box">
            <div class="stat-value">${avgSoft}%</div>
            <div class="stat-label">Avg Soft Skills</div>
          </div>
          <div class="stat-box">
            <div class="stat-value">${avgOverall}%</div>
            <div class="stat-label">Avg Overall Score</div>
          </div>
        `;
    }

    function renderCards(list){
        const container=document.getElementById('cardsContainer');
        container.innerHTML='';
        list.forEach(r=>{
            if(r.error){
                const card=document.createElement('div');
                card.className='card low';
                card.innerHTML=`
                    <div class="resume-name">${r.filename}</div>
                    <div class="error" style="margin-top:.5rem">Error: ${r.error}</div>
                `;
                container.appendChild(card);
                return;
            }
            let level='low';
            if(r.overallScore>=70)level='high';
            else if(r.overallScore>=40)level='medium';
            const card=document.createElement('div');
            card.className='card '+level;
            card.innerHTML=`
              <div class="card-header">
                <div class="resume-name">${r.filename}</div>
                <div>
                  <div class="score-circle ${level}">${r.overallScore}%</div>
                  <div class="score-label">Overall Match</div>
                </div>
              </div>
              <div class="score-grid">
                <div class="score-item">
                  <div class="score-item-label">Required Skills</div>
                  <div class="score-item-value">${r.requiredScore}%</div>
                  <div class="progress-bar"><div class="progress-fill" style="width:${r.requiredScore}%"></div></div>
                </div>
                <div class="score-item">
                  <div class="score-item-label">Soft Skills</div>
                  <div class="score-item-value">${r.softScore}%</div>
                  <div class="progress-bar"><div class="progress-fill" style="width:${r.softScore}%"></div></div>
                </div>
              </div>
              <div class="skills-block">
                <h4>✅ Found Required Skills (${r.foundRequired.length})</h4>
                <div style="min-height:20px">${r.foundRequired.map(s=>`<span class="skill-tag skill-found">${s}</span>`).join('') || '<span class="hint">None found</span>'}</div>
              </div>
              <div class="skills-block">
                <h4>❌ Missing Required Skills (${r.missingRequired.length})</h4>
                <div style="min-height:20px">${r.missingRequired.slice(0,5).map(s=>`<span class="skill-tag skill-missing">${s}</span>`).join('') || '<span class="hint">All required skills found!</span>'}</div>
                ${r.missingRequired.length > 5 ? `<span class="hint">...and ${r.missingRequired.length - 5} more</span>` : ''}
              </div>
              <div class="skills-block">
                <h4>❤️ Soft Skills Found (${r.foundSoft.length})</h4>
                <div style="min-height:20px">${r.foundSoft.map(s=>`<span class="skill-tag skill-found">${s}</span>`).join('') || '<span class="hint">None found</span>'}</div>
              </div>
            `;
            container.appendChild(card);
        });
    }

    function renderTable(list){
        const tbody=document.getElementById('tableBody');
        tbody.innerHTML='';
        list.forEach((r,i)=>{
            let badgeClass=''; 
            if(i===0)badgeClass='first';
            else if(i===1)badgeClass='second';
            else if(i===2)badgeClass='third';
            const tr=document.createElement('tr');
            tr.innerHTML=`
               <td><span class="rank-badge ${badgeClass}">${i<3 ? (['🥇','🥈','🥉'][i]+' '+(i+1)) : '#'+(i+1)}</span></td>
               <td><strong>${r.filename}</strong></td>
               <td><strong>${r.overallScore || '—'}%</strong></td>
               <td>${r.requiredScore || '—'}%</td>
               <td>${r.softScore || '—'}%</td>
            `;
            tbody.appendChild(tr);
        });
    }

    function switchView(ev,view){
        document.getElementById('cardsView').classList.add('hidden');
        document.getElementById('tableView').classList.add('hidden');
        document.querySelectorAll('.view-btn').forEach(b=>b.classList.remove('active'));
        if(view==='cards')document.getElementById('cardsView').classList.remove('hidden');
        else document.getElementById('tableView').classList.remove('hidden');
        ev.target.classList.add('active');
    }
</script>
</body>
</html>
'''

# We need to inject the HTML template into the Flask app
flask_app_updated = flask_app.replace('html_template', 'render_template_string(html_content)')

flask_app_final = '''
from flask import Flask, request, jsonify, render_template_string
from werkzeug.utils import secure_filename
import os
import PyPDF2
from docx import Document
import re

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Allowed file types
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt'}

html_content = \'\'\'''' + frontend_html + '''\'\'\'

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(filepath):
    """Extract text from PDF file"""
    try:
        text = ""
        with open(filepath, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

def extract_text_from_docx(filepath):
    """Extract text from DOCX file"""
    try:
        doc = Document(filepath)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\\n"
        return text
    except Exception as e:
        return f"Error reading DOCX: {str(e)}"

def extract_text_from_txt(filepath):
    """Extract text from TXT file"""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as file:
            return file.read()
    except Exception as e:
        return f"Error reading TXT: {str(e)}"

def extract_text(filepath, filename):
    """Extract text based on file type"""
    ext = filename.rsplit('.', 1)[1].lower()
    
    if ext == 'pdf':
        return extract_text_from_pdf(filepath)
    elif ext == 'docx':
        return extract_text_from_docx(filepath)
    elif ext == 'txt':
        return extract_text_from_txt(filepath)
    
    return ""

def find_skills_in_text(text, skills_list):
    """Find which skills are mentioned in the text"""
    text_lower = text.lower()
    found_skills = []
    
    for skill in skills_list:
        # Use word boundaries for more accurate matching
        pattern = r'\\b' + re.escape(skill.lower()) + r'\\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)
    
    return found_skills

def extract_contact_info(text):
    """Extract contact information"""
    info = {}
    
    # Email
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}'
    email_match = re.search(email_pattern, text)
    if email_match:
        info['email'] = email_match.group()
    
    # Phone
    phone_pattern = r'\\b(\\d{3}[-.]?\\d{3}[-.]?\\d{4}|\\+?\\d{1,3}[-.]?\\d{1,4}[-.]?\\d{1,9})\\b'
    phone_match = re.search(phone_pattern, text)
    if phone_match:
        info['phone'] = phone_match.group()
    
    return info

@app.route('/')
def index():
    return render_template_string(html_content)

@app.route('/api/analyze', methods=['POST'])
def analyze_resumes():
    """Analyze uploaded resumes"""
    
    if 'files' not in request.files:
        return jsonify({'error': 'No files provided'}), 400
    
    files = request.files.getlist('files')
    
    # Get skills from header
    skills_data = {}
    try:
        import json
        skills_header = request.headers.get('X-Skills-Data')
        if skills_header:
            skills_data = json.loads(skills_header)
    except:
        pass
    
    if not skills_data:
        return jsonify({'error': 'No skills data provided'}), 400
    
    results = []
    
    for file in files:
        if file and file.filename and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            try:
                # Extract text from resume
                resume_text = extract_text(filepath, filename)
                
                # Prepare all required skills
                all_required_skills = (
                    skills_data.get('languages', []) +
                    skills_data.get('frameworks', []) +
                    skills_data.get('databases', []) +
                    skills_data.get('tools', [])
                )
                
                soft_skills = skills_data.get('softskills', [])
                
                # Find matched skills
                found_required = find_skills_in_text(resume_text, all_required_skills)
                missing_required = [s for s in all_required_skills if s not in found_required]
                
                found_soft = find_skills_in_text(resume_text, soft_skills)
                missing_soft = [s for s in soft_skills if s not in found_soft]
                
                # Calculate scores
                required_score = 0
                if len(all_required_skills) > 0:
                    required_score = round((len(found_required) / len(all_required_skills)) * 100)
                
                soft_score = 0
                if len(soft_skills) > 0:
                    soft_score = round((len(found_soft) / len(soft_skills)) * 100)
                
                # Calculate overall score
                req_weight = skills_data.get('reqWeight', 70)
                soft_weight = skills_data.get('softWeight', 30)
                total_weight = req_weight + soft_weight
                
                if total_weight > 0:
                    overall_score = round((required_score * req_weight + soft_score * soft_weight) / total_weight)
                else:
                    overall_score = 0
                
                # Extract additional info
                contact_info = extract_contact_info(resume_text)
                
                result = {
                    'filename': filename,
                    'requiredScore': required_score,
                    'softScore': soft_score,
                    'overallScore': overall_score,
                    'foundRequired': found_required,
                    'missingRequired': missing_required,
                    'foundSoft': found_soft,
                    'missingSoft': missing_soft,
                    'contactInfo': contact_info,
                    'textPreview': resume_text[:300]
                }
                
                results.append(result)
                
            except Exception as e:
                print(f"Error processing {filename}: {str(e)}")
                results.append({
                    'filename': filename,
                    'error': str(e)
                })
            finally:
                # Clean up uploaded file
                if os.path.exists(filepath):
                    os.remove(filepath)
    
    return jsonify({'results': results})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
'''

# Save the final Flask app
with open('resume_analyzer_app.py', 'w') as f:
    f.write(flask_app_final)

print("✅ Created complete Flask app: resume_analyzer_app.py")
print("\n" + "="*60)
print("SETUP INSTRUCTIONS:")
print("="*60)
print("\n1. Install required packages:")
print("   pip install flask PyPDF2 python-docx")
print("\n2. Run the Flask app:")
print("   python resume_analyzer_app.py")
print("\n3. Open your browser to:")
print("   http://localhost:5000")
print("\n" + "="*60)
print("\n✨ KEY IMPROVEMENTS:")
print("  ✓ Actual PDF/DOCX/TXT file parsing")
print("  ✓ Real skill extraction from resume content")
print("  ✓ DIFFERENT scores for each resume based on skills mentioned")
print("  ✓ Word boundary matching (won't match 'Java' in 'JavaScript')")
print("  ✓ Handles multiple files efficiently")
print("\n" + "="*60)
