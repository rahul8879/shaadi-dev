// The only module responsible for HTTP requests.
export async function request(path, options = {}) {
  const response = await fetch('/api/' + path, {
    ...options, headers: {'Content-Type':'application/json', ...options.headers}
  });
  if (response.status === 204) return null;
  const data = await response.json();
  if (!response.ok) {
    const message = Array.isArray(data.detail) ? data.detail.map(x => x.msg).join('; ') : data.detail;
    throw new Error(message || 'Request failed');
  }
  return data;
}
