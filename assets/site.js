/* Lead forms on service and area pages. Same Web3Forms flow as the homepage. */
function sendLeadForm(e, form) {
  if (!window.fetch || !window.AbortController) return true;
  e.preventDefault();

  var previousError = form.querySelector('.lead-form-error');
  if (previousError) previousError.remove();
  if (form.querySelector('[name="botcheck"]').checked) return false;

  var submitBtn = form.querySelector('button[type="submit"]');
  var originalLabel = submitBtn ? submitBtn.innerHTML : '';
  if (submitBtn) { submitBtn.disabled = true; submitBtn.innerHTML = 'Sending…'; }

  var controller = new AbortController();
  var timeout = setTimeout(function () { controller.abort(); }, 20000);

  fetch(form.action, {
    method: 'POST',
    headers: { 'Accept': 'application/json' },
    body: new FormData(form),
    signal: controller.signal
  })
    .then(function (res) { if (!res.ok) throw new Error('Network error'); return res.json(); })
    .then(function (data) {
      if (!data || data.success !== true) throw new Error('Submission not accepted');
      clearTimeout(timeout);
      if (window.gtag) gtag('event', 'generate_lead', { form_id: form.id || 'lead-form', page_path: location.pathname });
      var done = document.createElement('div');
      done.className = 'form-success';
      done.setAttribute('role', 'status');
      done.innerHTML = '<strong>Thank you!</strong><p>Your request is on its way to Will. Expect a call back shortly, usually the same day.</p>';
      form.replaceWith(done);
    })
    .catch(function () {
      clearTimeout(timeout);
      if (submitBtn) { submitBtn.disabled = false; submitBtn.innerHTML = originalLabel; }
      var error = document.createElement('p');
      error.className = 'lead-form-error';
      error.setAttribute('role', 'alert');
      error.textContent = 'We could not confirm your request was received. Your details are still here. Please call (440) 840-3322, or try again.';
      form.appendChild(error);
    });
  return false;
}
