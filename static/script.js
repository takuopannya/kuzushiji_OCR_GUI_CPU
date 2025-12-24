document.addEventListener('DOMContentLoaded', async () => {
    // --- UI Elements ---
    const startScreen = document.getElementById('start-screen');
    const mainWorkspace = document.getElementById('main-workspace');
    const settingsModal = document.getElementById('settings-modal');

    // Buttons
    const modeSingleBtn = document.getElementById('mode-single');
    const modeBatchBtn = document.getElementById('mode-batch');
    const backToStartBtn = document.getElementById('back-to-start');
    const openSettingsBtn = document.getElementById('open-settings-btn');
    const workspaceSettingsBtn = document.getElementById('workspace-settings-btn');
    const closeModalBtn = document.querySelector('.close-modal');
    const saveSettingsBtn = document.getElementById('save-settings-btn');
    const selectFolderTrigger = document.getElementById('select-folder-trigger');
    const changeSaveFolderBtn = document.getElementById('change-save-folder-btn');
    const processBatchBtn = document.getElementById('process-batch-btn');

    // Steps
    const stepSetup = document.getElementById('step-setup');
    const initialSelectFolderBtn = document.getElementById('initial-select-folder-btn');
    const uploadSection = document.getElementById('upload-section');

    // Display Areas
    const workspaceContent = document.getElementById('workspace-content');
    const currentModeDisplay = document.getElementById('current-mode-display');
    const dropZone = document.getElementById('drop-zone');
    const dropText = document.getElementById('drop-text');
    const fileInput = document.getElementById('file-input');
    const folderInfoBar = document.getElementById('folder-info-bar');
    const folderPathDisplay = document.getElementById('folder-path-display');
    const globalActions = document.getElementById('global-actions');
    const loadingOverlay = document.getElementById('loading-overlay');
    const loadingText = document.getElementById('loading-text');

    // Settings Inputs
    const settingAutoCreateFolder = document.getElementById('setting-auto-create-folder');


    // Action Buttons
    const copyAllBtn = document.getElementById('copy-all-btn');

    const downloadAllBtn = document.getElementById('download-all-btn');

    // --- State ---
    let currentMode = null; // 'single' or 'batch'
    let outputDirHandle = null;
    let batchFiles = [];
    let appSettings = {

        auto_create_folder: true
    };

    // --- Initialization ---
    async function initApp() {
        await loadSettings();
        setupEventListeners();
    }

    async function loadSettings() {
        try {
            const res = await fetch('/api/settings');
            const data = await res.json();
            // appSettings.default_provider = data.default_provider || 'openai';
            // Keys are masked, but we can check existence
            updateSettingsUI(data);
        } catch (e) {
            console.error('Failed to load settings', e);
        }
    }

    function updateSettingsUI(data) {
        // No UI updates needed for keys anymore
    }

    function toggleProviderInputs() {
        // Removed
    }

    // --- Event Listeners ---
    function setupEventListeners() {
        // Mode Selection
        modeSingleBtn.addEventListener('click', () => setMode('single'));
        modeBatchBtn.addEventListener('click', () => setMode('batch'));
        backToStartBtn.addEventListener('click', showStartScreen);

        // Settings
        openSettingsBtn.addEventListener('click', openSettings);
        workspaceSettingsBtn.addEventListener('click', openSettings);
        closeModalBtn.addEventListener('click', closeSettings);
        window.addEventListener('click', (e) => {
            if (e.target === settingsModal) closeSettings();
        });

        saveSettingsBtn.addEventListener('click', saveSettings);

        // File/Folder Interaction
        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.classList.add('drag-over');
        });
        dropZone.addEventListener('dragleave', (e) => {
            e.preventDefault();
            dropZone.classList.remove('drag-over');
        });
        dropZone.addEventListener('drop', handleDrop);
        dropZone.addEventListener('click', (e) => {
            if (e.target !== selectFolderTrigger) {
                if (currentMode === 'single') fileInput.click();
                // In batch mode, we prefer the folder trigger button, but clicking blank area could trigger it too
                if (currentMode === 'batch') selectFolderTrigger.click();
            }
        });

        fileInput.addEventListener('change', (e) => handleFiles(Array.from(e.target.files)));
        selectFolderTrigger.addEventListener('click', handleFolderSelect);
        if (changeSaveFolderBtn) changeSaveFolderBtn.addEventListener('click', selectOutputFolder);
        if (initialSelectFolderBtn) initialSelectFolderBtn.addEventListener('click', selectOutputFolderFromStep);

        // Actions
        processBatchBtn.addEventListener('click', startBatchProcessing);
        copyAllBtn.addEventListener('click', () => handleBatchAction('copy'));

        downloadAllBtn.addEventListener('click', () => handleBatchAction('download'));
    }

    // --- Mode Handling ---
    function setMode(mode) {
        currentMode = mode;
        startScreen.classList.add('hidden');
        mainWorkspace.classList.remove('hidden');

        // Reset state
        workspaceContent.innerHTML = '';
        outputDirHandle = null;
        batchFiles = [];
        globalActions.style.display = 'none';
        processBatchBtn.classList.add('hidden');

        if (mode === 'single') {
            currentModeDisplay.innerText = 'モード: 単ファイル処理';
            currentModeDisplay.style.backgroundColor = '#e3f2fd';
            currentModeDisplay.style.color = '#1565c0';

            // Enforce Folder Selection First
            stepSetup.classList.remove('hidden');
            uploadSection.classList.add('hidden'); // Hide drop zone until folder is picked
            folderInfoBar.classList.add('hidden');

            dropText.innerText = '画像をドラッグ&ドロップ、またはクリックして選択';
            selectFolderTrigger.classList.add('hidden');

            fileInput.removeAttribute('webkitdirectory');
            fileInput.multiple = true;
        } else {
            currentModeDisplay.innerText = 'モード: フォルダ一括処理';
            currentModeDisplay.style.backgroundColor = '#f3e5f5';
            currentModeDisplay.style.color = '#7b1fa2';

            // Batch mode: Selection is part of the drop zone flow or setup
            stepSetup.classList.add('hidden');
            uploadSection.classList.remove('hidden');
            folderInfoBar.classList.remove('hidden');

            dropText.innerText = 'フォルダを選択してください';
            selectFolderTrigger.classList.remove('hidden');
            folderPathDisplay.innerText = '入力フォルダ: 未選択';
        }
    }

    function showStartScreen() {
        mainWorkspace.classList.add('hidden');
        startScreen.classList.remove('hidden');
        currentMode = null;
    }

    // --- Settings Logic ---
    function openSettings() {
        settingsModal.classList.remove('hidden');
        // Sync check state with appSettings (would need to track memory state vs saved state)
        // For simplicity, we just keep inputs as is or reload?
        // Let's reload keys masked state
        loadSettings();
        settingAutoCreateFolder.checked = appSettings.auto_create_folder;

    }

    function closeSettings() {
        settingsModal.classList.add('hidden');
        settingsStatus.innerText = '';
    }

    async function saveSettings() {
        settingsStatus.innerText = '保存中...';
        const updateData = {};

        // Update local memory
        appSettings.auto_create_folder = settingAutoCreateFolder.checked;

        try {
            const res = await fetch('/api/settings', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(updateData)
            });
            const result = await res.json();
            if (result.status === 'success') {
                settingsStatus.innerText = '設定を保存しました';
                settingsStatus.style.color = 'green';
                setTimeout(closeSettings, 1000);
            }
        } catch (e) {
            settingsStatus.innerText = '保存失敗: ' + e.message;
            settingsStatus.style.color = 'red';
        }
    }

    // --- File Handling ---
    async function handleDrop(e) {
        e.preventDefault();
        dropZone.classList.remove('drag-over');

        if (currentMode === 'batch') {
            // For batch, we really prefer FileSystemAccessAPI to write back
            // Dropping folders gives us handles in Chrome
            const items = Array.from(e.dataTransfer.items);
            const item = items[0];
            if (item && item.webkitGetAsEntry) {
                const entry = item.webkitGetAsEntry();
                if (entry.isDirectory) {
                    try {
                        // We can't easily get a Writeable Handle from Drop unless we use getAsFileSystemHandle (modern)
                        if (item.getAsFileSystemHandle) {
                            const handle = await item.getAsFileSystemHandle();
                            if (handle.kind === 'directory') {
                                await setupBatchFromHandle(handle);
                                return;
                            }
                        }
                        // Fallback (ReadOnly)
                        alert('フォルダの書き込み権限を取得するため、「フォルダを選択」ボタンを使用することを推奨します。');
                    } catch (err) {
                        console.error(err);
                    }
                }
            }
        } else {
            const files = Array.from(e.dataTransfer.files).filter(f => f.type.startsWith('image/'));
            if (files.length > 0) handleFiles(files);
        }
    }

    async function selectOutputFolderFromStep() {
        try {
            const dirHandle = await window.showDirectoryPicker({ mode: 'readwrite' });
            await setupOutputFolder(dirHandle);

            // Show main workspace
            stepSetup.classList.add('hidden');
            uploadSection.classList.remove('hidden');
            folderInfoBar.classList.remove('hidden');
        } catch (err) {
            if (err.name !== 'AbortError') alert('フォルダ選択エラー: ' + err.message);
        }
    }

    async function selectOutputFolder() {
        try {
            const dirHandle = await window.showDirectoryPicker({ mode: 'readwrite' });
            await setupOutputFolder(dirHandle);
        } catch (err) {
            if (err.name !== 'AbortError') alert('フォルダ選択エラー: ' + err.message);
        }
    }

    async function setupOutputFolder(dirHandle) {
        if (appSettings.auto_create_folder) {
            try {
                outputDirHandle = await dirHandle.getDirectoryHandle('OCR', { create: true });
                folderPathDisplay.innerText = `保存先: ${dirHandle.name} > OCR`;
            } catch (e) {
                console.error('Failed to create OCR folder', e);
                outputDirHandle = dirHandle;
                folderPathDisplay.innerText = `保存先: ${dirHandle.name}`;
            }
        } else {
            outputDirHandle = dirHandle;
            folderPathDisplay.innerText = `保存先: ${dirHandle.name}`;
        }
    }

    async function handleFolderSelect() {
        try {
            const dirHandle = await window.showDirectoryPicker({ mode: 'readwrite' });
            await setupBatchFromHandle(dirHandle);
        } catch (err) {
            if (err.name !== 'AbortError') alert('フォルダ選択エラー: ' + err.message);
        }
    }

    async function setupBatchFromHandle(dirHandle) {
        showLoading('フォルダをスキャン中...');
        folderPathDisplay.innerText = `入力フォルダ: ${dirHandle.name}`;

        // Setup Output Directory (Assuming Input Dir is base)
        await setupOutputFolder(dirHandle);

        // Scan files
        const files = [];
        async function scan(handle) {
            for await (const entry of handle.values()) {
                if (entry.kind === 'file') {
                    if (entry.name.match(/\.(jpg|jpeg|png|webp|bmp)$/i)) { // Simple extension check
                        files.push(await entry.getFile());
                    }
                } else if (entry.kind === 'directory' && entry.name !== 'OCR') {
                    // Skip OCR folder to avoid recursion loop if already exists
                    await scan(entry);
                }
            }
        }
        await scan(dirHandle);

        hideLoading();

        if (files.length === 0) {
            alert('画像ファイルが見つかりませんでした。');
            return;
        }

        batchFiles = files.sort((a, b) => a.name.localeCompare(b.name));

        // Preview files
        workspaceContent.innerHTML = `<div style="text-align: center; padding: 20px;">
            <h3>${batchFiles.length} 枚の画像が見つかりました</h3>
            <p>「一括処理開始」ボタンを押すと、順次処理を開始します。</p>
        </div>`;

        processBatchBtn.classList.remove('hidden');
        document.querySelector('.batch-actions-group').classList.add('hidden');
        globalActions.style.display = 'block';
    }

    async function handleFiles(files) {
        // Single Mode Logic 
        if (files.length === 0) return;

        // Keep outputDirHandle if set (don't set to null)
        // outputDirHandle = null; 

        workspaceContent.innerHTML = '';
        globalActions.style.display = 'block';

        for (const file of files) {
            await createBlockInWorkspace(file, true);
        }
    }

    // --- Processing Logic ---
    async function startBatchProcessing() {
        if (batchFiles.length === 0) return;
        processBatchBtn.classList.add('hidden');
        document.querySelector('.batch-actions-group').classList.remove('hidden'); // Show results actions
        workspaceContent.innerHTML = ''; // Clear preview
        globalActions.style.display = 'block';

        // Process sequentially
        for (const file of batchFiles) {
            await createBlockInWorkspace(file, true);
        }

        // Save Summary
        if (outputDirHandle) {
            await saveSummaryFile();
            if (false) {
                // await saveTranslationSummaryFile();
            }
        }

        alert('一括処理が完了しました。');
    }

    async function createBlockInWorkspace(file, autoRun = false) {
        const blockId = 'block-' + Math.random().toString(36).substr(2, 9);
        const block = document.createElement('div');
        block.className = 'workspace-block';
        block.id = blockId;
        block.dataset.filename = file.name;

        block.innerHTML = `
            <section class="image-viewer">
                <h3>${file.name}</h3>
                <div class="canvas-container">
                    <canvas id="canvas-${blockId}"></canvas>
                </div>
            </section>
            <section class="text-editor">
                <div class="panel">
                    <h2>OCR結果</h2>
                    <div class="status-indicator" id="status-${blockId}">待機中...</div>
                    <textarea id="result-${blockId}" class="ocr-result-textarea"></textarea>
                    <div class="actions">
                        <button id="copy-${blockId}" class="primary-btn">コピー</button>
                    </div>
                </div>
            </section>
        `;

        workspaceContent.appendChild(block);

        // Render Image
        const canvas = document.getElementById(`canvas-${blockId}`);
        const img = await loadImage(file);
        drawImageAndBoxes(canvas, img, []); // Draw initial image

        // Bind Buttons
        document.getElementById(`copy-${blockId}`).addEventListener('click', () => {
            const txt = document.getElementById(`result-${blockId}`).value;
            if (txt) navigator.clipboard.writeText(txt);
        });


        // Run OCR
        if (autoRun) {
            await runOCR(blockId, file, canvas, img);
            if (false) {
                const txt = document.getElementById(`result-${blockId}`).value;
                // if (txt) await runTranslation(blockId, txt, file.name);
            }
        }
    }

    async function runOCR(blockId, file, canvas, img) {
        const status = document.getElementById(`status-${blockId}`);
        const textarea = document.getElementById(`result-${blockId}`);

        status.innerText = '解析中...';
        status.style.color = 'blue';

        const formData = new FormData();
        formData.append('file', file);

        try {
            const res = await fetch('/api/ocr', { method: 'POST', body: formData });
            if (!res.ok) throw new Error('OCR Failed');
            const data = await res.json();

            let fullText = '';
            if (data.contents) {
                fullText = data.contents.map(item => item[4]).join('\n');
                drawImageAndBoxes(canvas, img, data.contents);
            }
            textarea.value = fullText;
            status.innerText = '完了';
            status.style.color = 'green';

            // Auto Save
            if (outputDirHandle) {
                await saveTextFile(file.name, '_text.txt', fullText);
                await saveImageFile(file.name, '_OCR.jpg', canvas);
                status.innerText += ' (保存済)';
            }
        } catch (e) {
            console.error(e);
            status.innerText = 'エラー';
            status.style.color = 'red';
        }
    }

    // Translation function removed
    async function runTranslation(blockId, text, filename) {
        // Removed
    }

    // --- Helpers ---
    function loadImage(file) {
        return new Promise((resolve, reject) => {
            const reader = new FileReader();
            reader.onload = (e) => {
                const img = new Image();
                img.onload = () => resolve(img);
                img.src = e.target.result;
            };
            reader.readAsDataURL(file);
        });
    }

    function drawImageAndBoxes(canvas, img, contents) {
        const ctx = canvas.getContext('2d');
        canvas.width = img.width;
        canvas.height = img.height;
        ctx.drawImage(img, 0, 0);

        if (!contents) return;
        ctx.strokeStyle = 'rgba(255, 0, 0, 0.7)';
        ctx.lineWidth = Math.max(2, img.width / 500);
        ctx.fillStyle = 'rgba(255, 0, 0, 0.1)';

        contents.forEach(item => {
            if (Array.isArray(item) && item.length >= 4) {
                const [x1, y1, x2, y2] = item;
                ctx.strokeRect(x1, y1, x2 - x1, y2 - y1);
                ctx.fillRect(x1, y1, x2 - x1, y2 - y1);
            }
        });
    }

    async function saveTextFile(originalName, suffix, content) {
        if (!outputDirHandle) return;
        try {
            const base = originalName.substring(0, originalName.lastIndexOf('.')) || originalName;
            const handle = await outputDirHandle.getFileHandle(`${base}${suffix}`, { create: true });
            const w = await handle.createWritable();
            await w.write(content);
            await w.close();
        } catch (e) { console.error('Save Text Failed', e); }
    }

    async function saveImageFile(originalName, suffix, canvas) {
        if (!outputDirHandle) return;
        try {
            const base = originalName.substring(0, originalName.lastIndexOf('.')) || originalName;
            const handle = await outputDirHandle.getFileHandle(`${base}${suffix}`, { create: true });
            const w = await handle.createWritable();
            const blob = await new Promise(r => canvas.toBlob(r, 'image/jpeg', 0.9));
            await w.write(blob);
            await w.close();
        } catch (e) { console.error('Save Image Failed', e); }
    }

    async function saveSummaryFile() {
        if (!outputDirHandle) return;
        const text = getAllResults();
        if (text) await saveTextFile('ocr_summary', '.txt', text);
    }

    // saveTranslationSummaryFile removed

    function getAllResults(isTrans = false) {
        const blocks = document.querySelectorAll('.workspace-block');
        let txt = '';
        blocks.forEach(b => {
            const selector = isTrans ? `textarea[id^="translation-result"]` : `textarea[id^="result"]`;
            const val = b.querySelector(selector)?.value;
            if (val) txt += `--- ${b.dataset.filename} ---\n${val}\n\n`;
        });
        return txt;
    }

    function handleBatchAction(action) {
        const txt = getAllResults(action === 'translate'); // If translating, we can't get text from results? No, translate action triggers translation
        // Wait, handleBatchAction('translate') triggers Batch Translation
        // Translation batch action removed

        const content = getAllResults(false);
        if (!content) return alert('No Content');

        if (action === 'copy') {
            navigator.clipboard.writeText(content);
            alert('Copied');
        } else if (action === 'download') {
            const a = document.createElement('a');
            a.href = URL.createObjectURL(new Blob([content], { type: 'text/plain' }));
            a.download = 'results.txt';
            a.click();
        }
    }

    function showLoading(text) {
        loadingText.innerText = text;
        loadingOverlay.classList.remove('hidden');
    }

    function hideLoading() {
        loadingOverlay.classList.add('hidden');
    }

    initApp();
});
