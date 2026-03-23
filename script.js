document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const promptInput = document.getElementById('prompt-input');
    const generateBtn = document.getElementById('generate-btn');
    const themeToggle = document.getElementById('theme-toggle');
    const livePreview = document.getElementById('live-preview');
    const codeDisplay = document.getElementById('code-display').querySelector('code');
    const downloadBtn = document.getElementById('download-btn');
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');
    const genLoader = document.getElementById('generation-loader');
    const btnLoader = generateBtn.querySelector('.loader-small');
    const btnText = generateBtn.querySelector('.btn-text');
    const exampleTags = document.querySelectorAll('.example-tags span');

    let currentGeneratedCode = "";

    // Theme Toggle Logic
    themeToggle.addEventListener('click', () => {
        const isDark = document.body.classList.toggle('dark-theme');
        document.body.classList.toggle('light-theme');
        themeToggle.querySelector('i').className = isDark ? 'fas fa-moon' : 'fas fa-sun';
    });

    // Example Prompt Click
    exampleTags.forEach(tag => {
        tag.addEventListener('click', () => {
            promptInput.value = `Create a professional ${tag.innerText} website with a modern aesthetic...`;
        });
    });

    // Tab Switching Logic
    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const tabId = btn.getAttribute('data-tab');
            
            // Update buttons
            tabBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            
            // Update content blocks
            tabContents.forEach(content => {
                content.classList.remove('active');
                if (content.id === `${tabId}-tab`) {
                    content.classList.add('active');
                }
            });
        });
    });

    // Generate Website Functionality
    generateBtn.addEventListener('click', async () => {
        const prompt = promptInput.value.trim();
        if (!prompt) {
            alert("Please enter a description for your website.");
            return;
        }

        // UI State: Loading
        setLoading(true);

        try {
            const response = await fetch('/generate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt: prompt })
            });

            const data = await response.json();

            if (data.error) {
                alert(data.error);
            } else {
                currentGeneratedCode = data.code;
                
                // Update Code Tab
                codeDisplay.textContent = currentGeneratedCode;
                
                // Update Preview Tab
                livePreview.srcdoc = currentGeneratedCode;
                
                // Show Download Button
                downloadBtn.classList.remove('hidden');
                downloadBtn.disabled = false;
            }
        } catch (error) {
            console.error("Error:", error);
            alert("An error occurred while generating the website. Please check your backend connection.");
        } finally {
            setLoading(false);
        }
    });

    // Download Functionality
    downloadBtn.addEventListener('click', () => {
        if (!currentGeneratedCode) return;

        const blob = new Blob([currentGeneratedCode], { type: 'text/html' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'generated-website.html';
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    });

    // Helper: Set Loading State
    function setLoading(isLoading) {
        generateBtn.disabled = isLoading;
        genLoader.classList.toggle('hidden', !isLoading);
        btnLoader.classList.toggle('hidden', !isLoading);
        btnText.style.opacity = isLoading ? '0.5' : '1';
        
        if (isLoading) {
            // Switch to preview tab automatically
            tabBtns[0].click();
        }
    }
});
