document.addEventListener('DOMContentLoaded', function() {
    const includeJobCheckbox = document.getElementById('includeJob');
    const jobSection = document.getElementById('jobSection');
    const analyzeForm = document.getElementById('analyzeForm');
    const loading = document.getElementById('loading');
    const results = document.getElementById('results');

    includeJobCheckbox.addEventListener('change', function() {
        if (this.checked) {
            jobSection.classList.remove('d-none');
        } else {
            jobSection.classList.add('d-none');
        }
    });

    analyzeForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const formData = new FormData(this);
        
        loading.classList.remove('d-none');
        results.innerHTML = '';
        
        try {
            const response = await fetch('/analyze', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (response.ok) {
                displayResults(data);
            } else {
                showError(data.detail || 'Analysis failed');
            }
        } catch (error) {
            showError('Network error: ' + error.message);
        } finally {
            loading.classList.add('d-none');
        }
    });

    function displayResults(data) {
        const ratingClass = getRatingClass(data.overall_rating);
        
        let skillsMatchHtml = '';
        if (Object.keys(data.skills_match).length > 0) {
            skillsMatchHtml = `
                <div class="mb-4">
                    <h5 class="section-title"><i class="fas fa-check-circle"></i> Skills Match</h5>
                    <div class="row">
                        ${Object.entries(data.skills_match).map(([skill, matched]) => `
                            <div class="col-md-6 mb-2">
                                <span class="${matched ? 'skill-matched' : 'skill-missing'}">
                                    <i class="fas fa-${matched ? 'check' : 'times'}"></i> ${skill}
                                </span>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
        }

        let missingSkillsHtml = '';
        if (data.missing_skills.length > 0) {
            missingSkillsHtml = `
                <div class="mb-4">
                    <h5 class="section-title"><i class="fas fa-exclamation-triangle"></i> Missing Skills</h5>
                    <div class="d-flex flex-wrap gap-2">
                        ${data.missing_skills.map(skill => `
                            <span class="badge bg-warning text-dark">${skill}</span>
                        `).join('')}
                    </div>
                </div>
            `;
        }

        let recommendationsHtml = '';
        if (data.recommendations.length > 0) {
            recommendationsHtml = `
                <div class="mb-4">
                    <h5 class="section-title"><i class="fas fa-lightbulb"></i> Recommendations</h5>
                    <ul class="list-unstyled">
                        ${data.recommendations.map(rec => `
                            <li class="mb-2"><i class="fas fa-arrow-right text-primary"></i> ${rec}</li>
                        `).join('')}
                    </ul>
                </div>
            `;
        }

        let contactInfoHtml = '';
        if (data.contact_info.emails && data.contact_info.emails.length > 0) {
            contactInfoHtml = `
                <div class="mb-4">
                    <h5 class="section-title"><i class="fas fa-envelope"></i> Contact Information</h5>
                    <p><strong>Emails:</strong> ${data.contact_info.emails.join(', ')}</p>
                </div>
            `;
        }

        const resultsHtml = `
            <div class="results-card fade-in">
                <div class="text-center mb-4">
                    <i class="fas fa-chart-line icon-large"></i>
                    <h3>Analysis Results</h3>
                </div>
                
                <div class="row mb-4">
                    <div class="col-md-6">
                        <div class="card h-100">
                            <div class="card-body text-center">
                                <h5>Overall Rating</h5>
                                <h2 class="${ratingClass}">${data.overall_rating}</h2>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="card h-100">
                            <div class="card-body text-center">
                                <h5>Job Match Score</h5>
                                <h2>${(data.job_match_score * 100).toFixed(1)}%</h2>
                                <div class="progress">
                                    <div class="progress-bar bg-primary" style="width: ${data.job_match_score * 100}%"></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="mb-4">
                    <h5 class="section-title"><i class="fas fa-cogs"></i> Skills Found (${data.skills_found.length})</h5>
                    <div class="d-flex flex-wrap gap-2">
                        ${data.skills_found.map(skill => `
                            <span class="badge bg-primary">${skill}</span>
                        `).join('')}
                    </div>
                </div>

                <div class="mb-4">
                    <h5 class="section-title"><i class="fas fa-clock"></i> Experience</h5>
                    <p class="h4">${data.experience_years} years</p>
                </div>

                ${skillsMatchHtml}
                ${missingSkillsHtml}
                ${recommendationsHtml}
                ${contactInfoHtml}
            </div>
        `;
        
        results.innerHTML = resultsHtml;
    }

    function getRatingClass(rating) {
        switch(rating.toLowerCase()) {
            case 'excellent': return 'rating-excellent';
            case 'good': return 'rating-good';
            case 'average': return 'rating-average';
            case 'poor': return 'rating-poor';
            default: return '';
        }
    }

    function showError(message) {
        results.innerHTML = `
            <div class="alert alert-danger fade-in" role="alert">
                <i class="fas fa-exclamation-circle"></i> <strong>Error:</strong> ${message}
            </div>
        `;
    }
});