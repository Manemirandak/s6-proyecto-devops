const health = document.querySelector('#health');
const category = document.querySelector('#category');
const documents = document.querySelector('#documents');
const count = document.querySelector('#count');

async function checkHealth() {
  try {
    const response = await fetch('/health');
    if (!response.ok) throw new Error('Servicio no disponible');
    health.className = 'status';
    health.innerHTML = '<span class="dot"></span> Servicio operativo';
  } catch (error) {
    health.className = 'status status-error';
    health.innerHTML = '<span class="dot"></span> Servicio no disponible';
  }
}

function render(items) {
  count.textContent = `${items.length} documento${items.length === 1 ? '' : 's'}`;
  documents.innerHTML = items.length ? items.map(item => `
    <tr><td>${item.codigo}</td><td>${item.titulo}</td><td>${item.categoria}</td><td>${item.version}</td><td>${item.fecha_actualizacion}</td></tr>
  `).join('') : '<tr><td colspan="5">No hay documentos para esta categoría.</td></tr>';
}

async function loadCategories() {
  const response = await fetch('/api/categorias');
  const categories = await response.json();
  categories.forEach(value => category.insertAdjacentHTML('beforeend', `<option value="${value}">${value}</option>`));
}

async function loadDocuments() {
  const query = category.value === 'Todos' ? '' : `?categoria=${encodeURIComponent(category.value)}`;
  const response = await fetch(`/api/documentos${query}`);
  if (!response.ok) throw new Error('No se pudo cargar el catálogo');
  render(await response.json());
}

category.addEventListener('change', () => loadDocuments().catch(() => { documents.innerHTML = '<tr><td colspan="5">Error al cargar el catálogo.</td></tr>'; }));
Promise.all([checkHealth(), loadCategories(), loadDocuments()]).catch(() => { documents.innerHTML = '<tr><td colspan="5">Error al conectar con la API.</td></tr>'; });
