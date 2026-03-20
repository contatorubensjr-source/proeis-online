const form = document.getElementById('jobForm');
const jobsEl = document.getElementById('jobs');
const logsEl = document.getElementById('logs');
let selectedJobId = null;

async function loadJobs() {
  const res = await fetch('/jobs');
  const data = await res.json();
  jobsEl.innerHTML = '';

  if (!data.jobs.length) {
    jobsEl.innerHTML = '<div>Nenhum job ainda.</div>';
    return;
  }

  data.jobs.slice().reverse().forEach(job => {
    const div = document.createElement('div');
    div.className = 'job-item';
    div.innerHTML = `
      <div class="job-title">Job ${job.id}</div>
      <div>Status: ${job.status}</div>
      <div>Evento: ${job.evento}</div>
      <div>Criado em: ${job.created_at}</div>
    `;
    div.onclick = () => {
      selectedJobId = job.id;
      loadJobLogs();
    };
    jobsEl.appendChild(div);
  });
}

async function loadJobLogs() {
  if (!selectedJobId) return;
  const res = await fetch(`/jobs/${selectedJobId}`);
  const data = await res.json();
  if (!data.ok) {
    logsEl.textContent = 'Job não encontrado.';
    return;
  }
  logsEl.textContent = data.job.logs.join('\n');
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const formData = new FormData(form);
  const res = await fetch('/jobs', {
    method: 'POST',
    body: formData,
  });
  const data = await res.json();
  if (data.ok) {
    selectedJobId = data.job.id;
    form.reset();
    await loadJobs();
    await loadJobLogs();
  } else {
    alert('Falha ao criar job.');
  }
});

setInterval(async () => {
  await loadJobs();
  await loadJobLogs();
}, 2000);

loadJobs();
